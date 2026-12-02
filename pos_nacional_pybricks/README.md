# 🧪 Validação Experimental Pós-Nacional: Pybricks 4.1.3 + UART Direta (~75 Hz)

> **Autor:** João Inácio Barros Ferreira — Capitão e Programador Principal (Equipe TECFLOR)  
> **Data dos Testes:** 01 de Dezembro de 2026

Esta pasta reúne os scripts e o fluxo de desenvolvimento sem fio validados após a Etapa Nacional da OBR 2026, substituindo o protocolo emulado `LPF2` no EV3-G pela leitura UART direta em tempo real no firmware **Pybricks 4.1.3**.

## 📂 Arquivos

* **`openmv_uart_linha_verdes.py`**: Executado na **OpenMV Cam H7 R2** em espaço de cor LAB (~75 FPS), enviando `id,correcao\n` pela `UART(3)` (pinos `P4` e `P5`) a `115200 bps`.
* **`ev3_pybricks_uart.py`**: Executado no **LEGO Mindstorms EV3** (`Port.S2`) com curva de desaceleração progressiva (*Smoothstep*) para locomoção por esteiras e parada imediata (`brake()`) nos marcadores verdes.

## ⚡ Fluxo de Deploy Sem Fio no Windows (`pybricks-cli` + VS Code)

Devido à limitação conhecida de descoberta Bluetooth Classic (RFCOMM) do EV3 nos navegadores modernos no Windows (`pybricks/support#2897`), a conexão sem fio e a transferência de código são realizadas via linha de comando oficial integrada ao VS Code:

1. **Instalar `uv` e `pybricks-cli` no PowerShell:**
   `winget install --id=astral-sh.uv -e`
   `uv tool install pybricks-cli`

2. **Parear e conectar o EV3 via RFCOMM:**
   * No tijolo EV3 (Pybricks 4.1.3): **Settings → Add new computer** e parear no Bluetooth do Windows.
   * No PowerShell:
     `pb connect --scan --transport rfcomm`
     `pb use --hub "RAYQUAZA"`

3. **Executar remotamente e ler o terminal serial:**
   `pb run ev3_pybricks_uart.py` (ou via atalho `Ctrl + Shift + B` configurado em `.vscode/tasks.json`).
