"""
Sistema de Alarme Residencial Simples - ESP32 / MicroPython

Esqueleto: setup de pinos e loop principal nao-bloqueante.
A maquina de estados completa e adicionada nos commits seguintes.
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
DEBOUNCE_MS = 50           # debounce do botao
ARMING_DELAY_MS = 5000     # tempo de saida apos armar
LED_BLINK_SLOW_MS = 500    # piscada lenta (ARMING)
LED_BLINK_FAST_MS = 120    # piscada rapida (TRIGGERED)
LOOP_PERIOD_MS = 10        # passo do loop principal


# ---------------------------------------------------------------------------
# Setup de hardware
# ---------------------------------------------------------------------------

# PIR: saida digital ativa-alta. Sem pull interno (PIR ja entrega nivel logico).
pir = Pin(PIN_PIR, Pin.IN)

# Botao: pull-up interno; a tecla aterra o pino quando pressionada.
# Nivel logico: 1 = solto, 0 = pressionado.
button = Pin(PIN_BUTTON, Pin.IN, Pin.PULL_UP)

# Atuadores: saidas digitais comuns.
led = Pin(PIN_LED, Pin.OUT, value=0)
buzzer = Pin(PIN_BUZZER, Pin.OUT, value=0)


# ---------------------------------------------------------------------------
# Loop principal
# ---------------------------------------------------------------------------

def main():
    print("[BOOT] Alarme inicializado")

    while True:
        # Tempo monotonico em ms; usado para temporizacao nao-bloqueante.
        now = time.ticks_ms()

        # Leitura crua das entradas (debounce/edge sera adicionado adiante).
        _ = button.value()
        _ = pir.value()

        # Mantem o periodo do loop estavel sem bloquear longos intervalos.
        elapsed = time.ticks_diff(time.ticks_ms(), now)
        if elapsed < LOOP_PERIOD_MS:
            time.sleep_ms(LOOP_PERIOD_MS - elapsed)


main()
