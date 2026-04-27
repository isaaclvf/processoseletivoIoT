"""
Sistema de Alarme Residencial Simples - ESP32 / MicroPython

Maquina de estados nao-bloqueante:
    DISARMED <-> ARMED (toggle pelo botao)

Os estados ARMING (delay de saida) e TRIGGERED (alarme disparado por PIR)
sao adicionados no proximo commit.
"""

from machine import Pin
import time


# ---------------------------------------------------------------------------
# Configuracao
# ---------------------------------------------------------------------------

# Pinos (ver diagram.json)
PIN_PIR = 13
PIN_BUTTON = 14
PIN_BUZZER = 26
PIN_LED = 27

# Tempos (ms). Centralizados para facilitar tuning.
DEBOUNCE_MS = 50           # filtro de bouncing do botao
ARMING_DELAY_MS = 5000     # tempo de saida apos armar (proximo commit)
LED_BLINK_SLOW_MS = 500    # piscada lenta (ARMING - proximo commit)
LED_BLINK_FAST_MS = 120    # piscada rapida (TRIGGERED - proximo commit)
LOOP_PERIOD_MS = 10        # passo do loop principal


# ---------------------------------------------------------------------------
# Setup de hardware
# ---------------------------------------------------------------------------

pir = Pin(PIN_PIR, Pin.IN)
button = Pin(PIN_BUTTON, Pin.IN, Pin.PULL_UP)
led = Pin(PIN_LED, Pin.OUT, value=0)
buzzer = Pin(PIN_BUZZER, Pin.OUT, value=0)


# ---------------------------------------------------------------------------
# Leitura do botao com debounce
# ---------------------------------------------------------------------------
# Botao com pull-up: nivel logico 1 = solto, 0 = pressionado.
# A leitura crua so e aceita como nova "estavel" depois de permanecer
# inalterada por DEBOUNCE_MS, eliminando ruido mecanico do contato.

_btn_state = {
    "stable": 1,           # ultimo nivel ja confirmado (apos debounce)
    "last_raw": 1,         # ultima leitura crua
    "last_change_ms": 0,   # quando last_raw mudou pela ultima vez
}


def read_button_edge(now):
    """Retorna True somente na borda de pressionamento (HIGH -> LOW estavel)."""
    raw = button.value()
    if raw != _btn_state["last_raw"]:
        # Bounce em curso: reinicia a janela de estabilidade.
        _btn_state["last_raw"] = raw
        _btn_state["last_change_ms"] = now
        return False
    if raw != _btn_state["stable"] and \
       time.ticks_diff(now, _btn_state["last_change_ms"]) >= DEBOUNCE_MS:
        _btn_state["stable"] = raw
        return raw == 0
    return False


# ---------------------------------------------------------------------------
# Saidas: tabela estado -> padrao de LED/buzzer
# ---------------------------------------------------------------------------
# Mantemos os efeitos visuais/sonoros como dados (e nao em ifs aninhados):
# adicionar um estado novo e so acrescentar uma linha aqui.
#
#   blink_ms = None  -> LED estatico no nivel "led"
#   blink_ms = N     -> LED alterna a cada N ms (ignora "led")

OUTPUT_TABLE = {
    "DISARMED": {"blink_ms": None, "led": 0, "buzzer": 0},
    "ARMED":    {"blink_ms": None, "led": 1, "buzzer": 0},
}

_blink_state = {"on": False, "last_toggle_ms": 0}


def drive_outputs(state, now):
    cfg = OUTPUT_TABLE[state]
    blink = cfg["blink_ms"]
    if blink is None:
        led.value(cfg["led"])
    else:
        if time.ticks_diff(now, _blink_state["last_toggle_ms"]) >= blink:
            _blink_state["on"] = not _blink_state["on"]
            _blink_state["last_toggle_ms"] = now
        led.value(1 if _blink_state["on"] else 0)
    buzzer.value(cfg["buzzer"])


# ---------------------------------------------------------------------------
# Maquina de estados
# ---------------------------------------------------------------------------
# Cada handler recebe o contexto (now, btn_edge, pir_value) e retorna o
# proximo estado. Despachado por dicionario para evitar if/elif crescente.

def handle_disarmed(now, btn_edge, pir_value):
    if btn_edge:
        return "ARMED"
    return "DISARMED"


def handle_armed(now, btn_edge, pir_value):
    if btn_edge:
        return "DISARMED"
    return "ARMED"


HANDLERS = {
    "DISARMED": handle_disarmed,
    "ARMED": handle_armed,
}


# ---------------------------------------------------------------------------
# Loop principal
# ---------------------------------------------------------------------------

def main():
    print("[BOOT] Alarme inicializado")
    state = "DISARMED"
    print("[STATE] init ->", state)

    while True:
        now = time.ticks_ms()

        btn_edge = read_button_edge(now)
        pir_value = pir.value()

        next_state = HANDLERS[state](now, btn_edge, pir_value)
        if next_state != state:
            print("[STATE]", state, "->", next_state)
            state = next_state

        drive_outputs(state, now)

        # Periodo estavel sem bloquear interrupcoes/leituras longas.
        elapsed = time.ticks_diff(time.ticks_ms(), now)
        if elapsed < LOOP_PERIOD_MS:
            time.sleep_ms(LOOP_PERIOD_MS - elapsed)


main()
