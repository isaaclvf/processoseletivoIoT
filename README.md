# Processo Seletivo – Intensivo Maker | IoT
## Etapa Prática – Sistemas Embarcados

Bem-vindo(a) à **etapa prática do processo seletivo para o Intensivo Maker | IoT**.

Esta atividade tem como objetivo avaliar suas competências em **Sistemas Embarcados**, com foco em **organização de projeto, lógica de firmware e simulação de hardware**, a partir da aplicação prática dos conhecimentos adquiridos nos cursos EAD da etapa anterior.

> 🎯 **Objetivo principal**  
> Avaliar sua capacidade de **planejar, estruturar e desenvolver** uma solução funcional de sistemas embarcados, seguindo boas práticas de engenharia.

---

## 🏁 Passo 0 – Antes de Tudo

Se você **nunca utilizou Git ou GitHub**, não se preocupe.  
Siga atentamente os passos abaixo — eles fazem parte do processo de aprendizagem esperado.

---

### 1️⃣ Criação de Conta no GitHub

1. Acesse: https://github.com  
2. Clique em **Sign up**  
3. Crie sua conta gratuita seguindo as instruções da plataforma  

> 📌 O GitHub será utilizado para:
> - Envio do seu projeto  
> - Versionamento do código  
> - Correção e validação automática via GitHub Actions  

---

### 2️⃣ Instalação do Git

O **Git** é a ferramenta responsável pelo controle de versões do seu código.

### Windows
Baixe e instale o **Git Bash**:  
https://git-scm.com/downloads

### Linux / macOS
Verifique se o Git já está instalado:

```bash
git --version
```
> Caso não esteja, instale pelo gerenciador de pacotes do seu sistema.

## ⚙ Passo 1 – Preparando o Ambiente

Para desenvolver o desafio, você deverá criar uma cópia deste repositório no seu GitHub.

### 1️⃣ Fork do Repositório
No canto superior direito desta página, clique em Fork

<img width="219" height="45" alt="image" src="https://github.com/user-attachments/assets/5d629626-513a-445c-ba0f-e5bb3e225187" />


Uma cópia do repositório será criada no seu perfil do GitHub

> 🔎 O Fork permite que você trabalhe de forma independente, sem alterar o repositório original do processo seletivo.

### 2️⃣ Clone do Repositório

No repositório do seu Fork, clique em **<> Code**

<img width="149" height="52" alt="image" src="https://github.com/user-attachments/assets/abbd331b-a005-4633-89c6-afd16acbe828" />

Copie a URL e execute no terminal:

```bash
git clone https://github.com/SEU_USUARIO/nome-do-repositorio.git
cd nome-do-repositorio
```

> O comando git clone cria uma cópia local do repositório para desenvolvimento.

### 3️⃣ Preparação do Ambiente de Execução

Você pode executar o projeto de duas formas. Escolha apenas uma.

#### 🔹 Opção A – Ambiente Python Local

**Requisitos:**

- Python 3.10 ou 3.11
- pip

**Instale as dependências:**

```bash
pip install -r requirements.txt
```

#### 🔹 Opção B – Dev Container (Recomendado)

Este repositório inclui um Dev Container, garantindo um ambiente padronizado.

**Requisitos:**

- VS Code
- Docker instalado
- Extensão Dev Containers

**Passos:**

1. Abra o repositório no VS Code
2. Clique em “Reopen in Container”
3. Aguarde a criação automática do ambiente

> ➡️ Todas as dependências serão instaladas automaticamente.

## 🔐 Passo 2 – Criando sua API Key do Wokwi

A simulação do projeto será executada automaticamente via GitHub Actions, utilizando o Wokwi CLI.

Para isso, você precisa gerar uma API Key.

1. Acesse: https://wokwi.com/dashboard/ci
2. Faça login (Google ou GitHub)
3. Clique em Generate API Token
4. Copie a chave gerada (exemplo: wokwi-xxxxxxxx)

>⚠️ Importante
- Nunca faça commit dessa chave
- Ela deve ser armazenada apenas como secret no GitHub

## 🔒 Passo 3 – Configurando a API Key no GitHub (Secrets)

**No repositório do seu Fork:**

1. Vá em Settings
2. Acesse Secrets and variables → Actions
3. Clique em New repository secret
4. Nome: `WOKWI_CLI_TOKEN`
5. Valor: sua chave gerada
6. Salve

> ✔️ As GitHub Actions do template já estão preparadas para usar essa variável automaticamente.
> O nome `WOKWI_CLI_TOKEN` é o esperado pela ação oficial `wokwi/wokwi-ci-action@v1`.

## 🧠 Passo 4 – Desafio Técnico

Você deverá desenvolver um projeto de sistemas embarcados simulados, utilizando Python e Wokwi.

### 📁 Estrutura mínima esperada

```text
/project
 ├── src/
 │   └── main.py        # Código principal do projeto
 ├── wokwi.toml         # Configuração da simulação
 ├── diagram.json       # Circuito no Wokwi
 └── README.md          # Explicação do seu projeto
```

> Você pode expandir essa estrutura se desejar, desde que mantenha os arquivos essenciais.

### 🛠 Como Desenvolver seu Projeto

O desenvolvimento acontece principalmente nos arquivos abaixo:

#### 1️⃣ src/main.py

- Código Python executado na simulação
- Implementa a lógica do sistema embarcado
- Exemplos: controle de LEDs, leitura de sensores, estados, temporizações, etc.

#### 2️⃣ diagram.json

- Define o hardware virtual do projeto
- Componentes como:
  - LEDs
  - Botões
  - Sensores
  - Placa microcontroladora

#### 3️⃣ wokwi.toml

- Configura a simulação:
  - Tipo de placa
  - Framework
  - Dependências adicionais

#### 4️⃣ Commit e Push

Após suas alterações:

```bash
git add .
git commit -m "Descrição clara do que foi feito"
git push
```
### ⚙ Execução Automática (GitHub Actions)

A cada push, o GitHub Actions irá automaticamente:

- Executar o pipeline de build
- Rodar a simulação via Wokwi CLI
- Validar que o projeto executa sem erros

### 📌 Caso algo falhe:

- Vá até a aba Actions
- Analise os logs da execução
- Corrija e envie novamente

## 📊 Critérios de Avaliação

Esta etapa será avaliada considerando:

- Funcionamento correto da simulação
- Código organizado e legível
- Estrutura de arquivos correta
- Uso adequado do Wokwi
- Commits claros e bem descritos
- Projeto executando sem falhas nas Actions

---

## 📎 Submissão Final

Após concluir o desenvolvimento:

1. Verifique se o projeto **executa sem erros** nas GitHub Actions  
2. Confirme que todos os arquivos obrigatórios estão presentes  
3. Copie o link do **seu repositório no GitHub**

📤 Envie o link conforme as orientações do processo seletivo na plataforma **Moodle**.

---

## 📝 Relatório do Candidato

O arquivo **`README.md` do seu repositório** deve ser utilizado como o  
**relatório final do desafio técnico**.

Preencha todas as seções abaixo de forma **clara, objetiva e técnica**.

> 💡 **Dica importante**  
> Não é necessário um relatório extenso.  
> O principal critério é demonstrar **clareza nas decisões técnicas**, organização e entendimento do sistema embarcado desenvolvido.

---

### 👤 Identificação do Candidato

- **Nome completo:** Isaac Farias
- **GitHub:** [@isaaclvf](https://github.com/isaaclvf)

---

## 1️⃣ Visão Geral da Solução

**Sistema de Alarme Residencial Simples** simulado em ESP32 com MicroPython no Wokwi.

O sistema usa quatro componentes — sensor PIR (movimento), botão (armar/desarmar), LED (indicação de estado) e buzzer (sirene) — coordenados por uma máquina de estados finita não-bloqueante de quatro estados.

Interação do usuário:

- **Pressionar o botão** com o alarme **desarmado** inicia a contagem de saída de 5 s (LED piscando lento). Ao final, o sistema arma.
- **Pressionar o botão** novamente em qualquer momento (durante a saída, armado, ou disparado) **desarma** o sistema.
- Com o sistema **armado**, qualquer detecção do PIR dispara o alarme: buzzer toca e LED pisca rapidamente até o usuário desarmar.

---

## 2️⃣ Arquitetura do Sistema Embarcado

### Máquina de estados

```mermaid
stateDiagram-v2
    [*] --> DISARMED
    DISARMED --> ARMING: botão (borda)
    ARMING --> ARMED: timeout 5s
    ARMING --> DISARMED: botão (borda)
    ARMED --> TRIGGERED: PIR HIGH
    ARMED --> DISARMED: botão (borda)
    TRIGGERED --> DISARMED: botão (borda)
```

| Estado      | LED            | Buzzer | Reage a            | Próximo                        |
|-------------|----------------|--------|--------------------|--------------------------------|
| `DISARMED`  | apagado        | mudo   | botão              | `ARMING`                       |
| `ARMING`    | piscando lento | mudo   | botão / timeout 5s | `DISARMED` / `ARMED`           |
| `ARMED`     | aceso          | mudo   | botão / PIR HIGH   | `DISARMED` / `TRIGGERED`       |
| `TRIGGERED` | piscando rápido| ativo  | botão              | `DISARMED`                     |

### Organização do `src/main.py`

O firmware é dividido em blocos coesos, cada um com responsabilidade única:

1. **Configuração** — pinos e tempos centralizados como constantes (`DEBOUNCE_MS`, `ARMING_DELAY_MS`, períodos de blink, `LOOP_PERIOD_MS`).
2. **Setup de hardware** — instâncias de `Pin` (botão com `Pin.PULL_UP` interno).
3. **`read_button_edge(now)`** — debounce por janela de estabilidade; só retorna `True` na borda de pressionamento HIGH→LOW.
4. **`drive_outputs(state, now)`** — tabela `OUTPUT_TABLE` mapeia cada estado a `(blink_ms, led, buzzer)`. O LED alterna comparando `time.ticks_diff` com `last_toggle_ms` — sem `sleep` longo.
5. **FSM** — `HANDLERS` é um dicionário de `state -> handler(now, btn_edge, pir)`; cada handler retorna o próximo estado. Adicionar um estado novo é uma linha no dicionário e uma função.
6. **Loop principal** — lê entradas, despacha para o handler do estado atual, registra transições no log e aplica as saídas. Em cada iteração compensa o tempo gasto para manter um período estável de 10 ms.

### Fluxo de dados

```
PIR.value() ──┐
button.value()─┤        ┌──────────────────────────┐
              ├──────►  │  HANDLERS[state](...)    │ ──► next_state
read_button_edge(now)   │  (debounce + transições) │
              │         └──────────────────────────┘        │
              └────────────────────► drive_outputs(state, now)
                                            │
                                            ├──► led
                                            └──► buzzer
```

---

## 3️⃣ Componentes Utilizados na Simulação

Componentes definidos em [`diagram.json`](diagram.json):

| Componente            | Wokwi part                  | Pino ESP32 | Função no sistema                           |
|-----------------------|-----------------------------|------------|---------------------------------------------|
| ESP32 DevKit-C V4     | `board-esp32-devkit-c-v4`   | —          | Microcontrolador hospedeiro do MicroPython  |
| Sensor PIR            | `wokwi-pir-motion-sensor`   | `GPIO13`   | Detecta movimento → dispara `TRIGGERED`     |
| Botão táctil          | `wokwi-pushbutton`          | `GPIO14`   | Arma / desarma (entrada com `PULL_UP`)      |
| LED de status         | `wokwi-led`                 | `GPIO27`   | Indicação visual do estado da FSM           |
| Resistor 220 Ω        | `wokwi-resistor`            | —          | Limitador de corrente do LED                |
| Buzzer                | `wokwi-buzzer`              | `GPIO26`   | Sirene em `TRIGGERED`                       |

Diretrizes de layout adotadas: entradas (PIR, botão) à esquerda do ESP32 e atuadores (LED, buzzer) à direita; cores de fio padronizadas (vermelho=VCC, preto=GND, amarelo=PIR, azul=botão, verde=LED, branco=buzzer).

---

## 4️⃣ Decisões Técnicas Relevantes

- **FSM tabular em vez de `if/elif` aninhado.** Cada estado é um handler puro `(now, btn_edge, pir) → next_state`, despachado por dicionário. Adicionar/alterar comportamento isola a mudança a uma única função, sem efeitos colaterais em outros estados.
- **Saídas como dados (`OUTPUT_TABLE`).** Padrões visuais e sonoros são declarados em uma tabela `state → (blink_ms, led, buzzer)`. Isso elimina lógica de controle de LED/buzzer espalhada pelo código e torna o comportamento visual auditável de relance.
- **Temporização não-bloqueante com `time.ticks_ms()`.** O firmware nunca usa `sleep` longo: todos os tempos (debounce, atraso de saída, blink) são contagens de ticks comparadas dentro do loop principal. Isso garante que o sistema sempre reaja ao botão e ao PIR em até `LOOP_PERIOD_MS` (10 ms).
- **Debounce por janela de estabilidade.** A leitura crua só é promovida a "estável" depois de permanecer inalterada por `DEBOUNCE_MS` (50 ms), eliminando o ruído mecânico típico de chaves táteis. A detecção de borda evita re-trigger enquanto o usuário segura o botão.
- **`Pin.PULL_UP` interno no botão.** Reduz componentes do diagrama (não precisa de resistor externo) e padroniza nível lógico: `1 = solto`, `0 = pressionado`.
- **Logs estruturados** (`[BOOT]` e `[STATE] X -> Y`). Servem ao mesmo tempo como prova de execução para o `expect_text` do CI e como rastro de depuração humano. Cada transição produz exatamente uma linha.
- **Constantes nomeadas no topo do arquivo.** `DEBOUNCE_MS`, `ARMING_DELAY_MS`, períodos de blink — todos centralizados, para que o ajuste de qualquer comportamento temporal seja uma mudança de uma linha.
- **Fluxo `develop` / `main`.** Trabalho diário em `develop` (CI executa em todo push); `main` recebe apenas via PR com pipeline verde. Tags `vX.Y.Z` em `main` marcam releases.
- **Conventional Commits.** Histórico semântico (`feat:`, `fix:`, `ci:`, `chore:`, `docs:`) facilita gerar changelogs e revisar alterações por categoria.

---

## 5️⃣ Resultados Obtidos

### Comportamento observado na simulação

- Boot do MicroPython e inicialização da FSM em `DISARMED` com LED apagado e buzzer mudo.
- Botão dispara transição para `ARMING` e LED começa a piscar lento; após 5 s, transita para `ARMED` (LED estático aceso).
- Em `ARMED`, ativar o PIR no Wokwi imediatamente leva o sistema a `TRIGGERED`: buzzer ligado e LED piscando rápido.
- Botão pressionado em `TRIGGERED` (ou em qualquer estado armado) retorna a `DISARMED`, silenciando o buzzer e apagando o LED.
- Botão segurado por mais de 50 ms gera **uma única** transição (debounce + detecção de borda funcionando).

### Log serial (capturado pelo CI como artefato `wokwi-serial-log`)

```text
[BOOT] Alarme inicializado
[STATE] init -> DISARMED
[STATE] DISARMED -> ARMING
[STATE] ARMING -> ARMED
[STATE] ARMED -> TRIGGERED
[STATE] TRIGGERED -> DISARMED
```

O artefato completo fica disponível na aba **Actions → run → Artifacts → `wokwi-serial-log`** para inspeção pós-execução.

### Cobertura dos requisitos

| Requisito                                       | Status |
|-------------------------------------------------|--------|
| Componentes: PIR, buzzer, LED, botão            | ✔️      |
| Estado `desarmado`                              | ✔️      |
| Estado `armado`                                 | ✔️      |
| Movimento → dispara alarme                      | ✔️      |
| Debounce no botão                               | ✔️      |
| Estados bem definidos                           | ✔️ (FSM tabular com 4 estados) |
| Pipeline GitHub Actions executando              | ✔️      |

---

## 6️⃣ Comentários Adicionais

### Limitações conhecidas

- **PIR no Wokwi é simulado por clique** — não há ruído real, então o teste mede a lógica de transição, não a sensibilidade do sensor.
- **Sem persistência de estado entre reboots.** Se o ESP32 reinicia em `ARMED`, ele volta para `DISARMED`. Em produção, um flag em `nvs` (Non-Volatile Storage) resolveria.
- **Alarme estritamente local.** Não há notificação externa (Wi-Fi/MQTT) — fora do escopo proposto.
- **Buzzer ligado/desligado em onda quadrada de 50 Hz** (período do toggle no estado `TRIGGERED` herda o blink rápido). Para um som mais característico, seria preciso PWM com `machine.PWM`.

### Melhorias futuras (não implementadas para evitar overengineering)

- Senha/PIN de desarme via teclado matricial.
- Múltiplas zonas (vários PIRs com identificação de origem do disparo).
- Notificação por MQTT em `TRIGGERED`.
- Padrão de pitido (ex.: padrão SOS) com PWM no buzzer durante `TRIGGERED`.

### Principais aprendizados

- Modelar comportamento como **dados** (`OUTPUT_TABLE`, `HANDLERS`) deixa o firmware menor e mais fácil de evoluir.
- Loop não-bloqueante com `time.ticks_ms()` é uma técnica simples mas extremamente eficaz — substitui `delay` em quase todos os contextos embarcados.
- Pipeline de CI com `expect_text` real + artefato de log transforma a simulação Wokwi em um teste reprodutível e auditável.

---

> ✅ Este relatório faz parte da avaliação técnica.  
> Clareza, objetividade e organização são tão importantes quanto o funcionamento do código.

---

## 🆘 Suporte

Em caso de dúvidas:

- Consulte o material dos cursos EAD
- Leia atentamente este README
- Analise os logs das GitHub Actions
- Utilize os canais oficiais para contato com os instrutores

Boa sorte no processo seletivo.
Mostre sua capacidade de pensar como um engenheiro de sistemas embarcados.
****
