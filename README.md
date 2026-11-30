# 🤖 Visão Computacional Embarcada (TinyML + Fusão de Sensores) no LEGO Mindstorms EV3 — OBR Nível 2

> **Projeto de Engenharia Aplicada à Olimpíada Brasileira de Robótica (OBR — Etapa Nacional 2026)**  
> Arquitetura híbrida de visão artificial (**FOMO + Blobs LAB**) integrada ao sensor laser **ToF VL53L1X** e comunicação serial emulada **LPF2 (UART)** com o **LEGO Mindstorms EV3-G**.

---

## 📌 Sumário
1. [A Concepção do Projeto](#-1-a-concepção-do-projeto-unindo-a-ia-ao-kit-lego)
2. [Demonstração Prática em Vídeo](#-2-demonstração-prática-em-vídeo)
3. [Arquitetura de Pastas do Repositório](#-3-arquitetura-de-pastas-do-repositório)
4. [Engenharia de Hardware e Óptica](#-4-engenharia-de-hardware-e-óptica)
5. [Engenharia de Software, TinyML e Visão Clássica](#-5-engenharia-de-software-tinyml-e-visão-clássica)
6. [Engenharia Eletrônica e Protocolos (LPF2 / I2C)](#-6-engenharia-eletrônica-e-protocolos-lpf2--i2c)
7. [Evolução das Plataformas (ESP32-CAM → ESP32-S3 → OpenMV H7 R2)](#-7-evolução-das-plataformas)
8. [Fusão de Sensores e Payload Dinâmico no EV3-G](#-8-fusão-de-sensores-e-payload-dinâmico-no-ev3-g)
9. [Resultados na Etapa Nacional (OBR 2026) e Evolução Projetada](#-9-resultados-na-etapa-nacional-obr-2026-e-evolução-projetada)
10. [Créditos, Ferramentas e Referências Técnicas](#-10-créditos-ferramentas-e-referências-técnicas)

---

## 💡 1. A Concepção do Projeto: Unindo a IA ao Kit LEGO

* **O Problema:** O kit **LEGO Mindstorms EV3** oferece excelente robustez mecânica para locomoção na pista da OBR, porém seus sensores nativos são insuficientes para a arena de resgate (Nível 2): exigem proximidade extrema, sofrem forte interferência da iluminação dos ginásios e não detectam objetos tridimensionais (esferas prateadas e pretas) a distância.
* **A Meta Estratégica:** Desenvolver um sistema de visão embarcada rodando redes neurais localmente (**TinyML / FOMO**) aliado a um sensor de distância a laser (**ToF**), eliminando a "varredura cega" e guiando o robô LEGO de forma preditiva até as vítimas e áreas de descarte.

---

## 🎥 2. Demonstração Prática em Vídeo

* **[Vídeo 1 — Visão Computacional em Tempo Real (OpenMV IDE)](https://youtu.be/Z7FSEEPfymo):** Framebuffer da OpenMV Cam H7 R2 executando o modelo FOMO e rastreando simultaneamente os centroides das esferas prata e preta.
* **[Vídeo 2 — Resgate Autônomo Guiado por IA + Laser ToF e ida ao verde via Find_Blobs](https://youtu.be/Z6euMkc24_0):** Sequência completa na arena: busca rotacional, centralização no eixo X, aproximação guiada pelo sensor ToF (pino W do EV3-G), recuo de segurança e acionamento da garra, busca do blob verde e aproximação, giro no próprio eixo para preparar a caçamba para despejar.

---

## 📂 3. Arquitetura de Pastas do Repositório

```text
obr-ev3g-tinyml-vision/
├── README.md                              # Documentação completa de engenharia (este arquivo)
├── openmv_h7_r2/                          # Versão Final (Etapa Nacional OBR 2026) — Protocolo UART LPF2
│   ├── main.py                            # Pipeline híbrido: FOMO + Blobs LAB + ToF VL53L1X + LPF2 (baseado na OFDL)
│   ├── LPF2.py                            # Biblioteca de emulação UART LEGO (Tufts CEEO / Anthony Hsu / OFDL)
│   ├── ei-model.tflite                    # Rede neural FOMO quantizada (Edge Impulse)
│   └── ei-model.txt                       # Rótulos das classes (prata / preta)
├── esp32_s3_cam/                          # Fase 2 — Protocolo I2C (Bloco Dexter Industries EV3-G)
│   ├── main.cpp                           # Inferência FOMO + Slave I2C Dual-Core (FreeRTOS)
│   ├── visualizador.py                    # Framebuffer remoto em Python/OpenCV + coleta de dataset
│   ├── coletor_fotos.cpp                  # Firmware ESP32-S3 para captura periódica 240x240 via Serial
│   ├── salvar_fotos_serial.py             # Receptor Python para reconstruir e salvar os JPEGs no PC
│   └── lib/
│       └── S3_inferencing.zip             # Biblioteca C++ do modelo FOMO exportada pelo Edge Impulse (extrair em lib/)
├── esp32_cam_legado/                      # Fase 1 — Protótipo inicial AI-Thinker ESP32-CAM (UART)
│   ├── main.cpp                           # Inferência FOMO 96x96 + Serial UART
│   └── lib/
│       └── champion_inferencing.zip       # Biblioteca C++ do modelo FOMO inicial (extrair em lib/)
└── docs/
    └── guia-trocar-modelo-fomo-esp32s3.pdf # Manual técnico de deploy Edge Impulse + PlatformIO
```

## 🛠️ 4. Engenharia de Hardware e Óptica

### Desafio 4.1: Limitações da ESP32-CAM e Superaquecimento por Compartilhamento de Pinos
* **Problema:** Os primeiros testes com a AI-Thinker ESP32-CAM operavam no limite dos núcleos (~1.5 FPS) e compartilhavam o pino de clock com o LED Flash frontal, gerando aquecimento excessivo e ruído térmico na imagem.
* **Solução:** Migração para a **ESP32-S3-CAM N16R8** (Xtensa LX7 com aceleração vetorial **ESP-NN** e câmera OV5640), derrubando a inferência de `614 ms` para `90–115 ms` (~7 FPS reais considerando captura JPEG + conversão RGB888 + inferência FOMO) e isolando completamente o barramento dos GPIOs.

### Desafio 4.2: Reflexo Especular da Esfera Prata e Erro de Escala
* **Problema:** A esfera prata atua como um espelho esférico perfeito, refletindo o ambiente ao redor. Além disso, modelos **FOMO** retornam apenas o **centroide `(x, y)`** (sem *bounding box* real de largura/altura), tornando impossível estimar distância apenas pelo tamanho visual.
* **Solução:** Integração de um sensor **Laser ToF** (`VL53L0X` na fase ESP32 e `VL53L1X` na fase OpenMV). A IA assume estritamente o rastreamento nos eixos **X e Y**, enquanto o laser ToF fornece a distância milimétrica real no **eixo Z**.

### Desafio 4.3: Alinhamento Dinâmico nas Áreas de Descarte
* **Solução (Engenharia Mecânica de Contato):** A câmera centraliza o triângulo de descarte enquanto o sensor ToF monitora a aproximação até a parede da arena. Ao atingir a distância limite, o robô executa um avanço controlado contra a parede reta, alinhando mecanicamente o chassi e a garra antes do despejo.

---

## 🧠 5. Engenharia de Software, TinyML e Visão Clássica

### Desafio 5.1: Prevenção de *Overfitting* no Dataset
* **Solução:** Construção de um **Dataset Híbrido** no Edge Impulse combinando ~400 imagens base (`MobileNetV2 0.35`, atingindo **93.3% de F1-Score**) com capturas reais feitas diretamente na lente do robô sob diferentes iluminações. Na fase ESP32-S3, foi desenvolvido o utilitário **`visualizador.py`** em Python/OpenCV para emular um framebuffer em tempo real via USB OTG e automatizar a captura de amostras (`tecla A`).

### Desafio 5.2: Arquitetura Híbrida (FOMO + Visão Clássica LAB)
* **Problema:** Tentativas de usar apenas visão clássica (`find_blobs` + `find_circles`) falharam na esfera prata porque seus reflexos geravam histogramas idênticos aos da lona branca/cinza. Por outro lado, treinar classes grandes de paredes na rede neural consumia memória e reduzia o FPS.
* **Solução:** Pipeline híbrido simultâneo na **OpenMV Cam H7 R2**:
  1. **TinyML (FOMO):** Processa exclusivamente as esferas (**Prata** e **Preta**) com alta resiliência a reflexos (~18 FPS reais na OpenMV IDE).
  2. **Visão Clássica (`find_blobs` em espaço LAB):** Detecta os triângulos **Vermelho** e **Verde** usando limiares restritos sem custo computacional extra.
  3. **Hierarquia de Prioridade:** `Esfera Prata > Esfera Preta > Área de Descarte (Vermelho/Verde)`.

---

## ⚡ 6. Engenharia Eletrônica e Protocolos (LPF2 / I2C)

### Desafio 6.1: Quedas de Tensão (*Brownouts*) e *Watchdog Reset*
* **Solução:** Isolamento elétrico da câmera com alimentação dedicada via célula Li-ion regulada, eliminando resets por pico de corrente (`TG0WDT_SYS_RESET`) durante o acionamento simultâneo da câmera e do laser ToF.

### Desafio 6.2: A Descoberta dos Níveis Lógicos Ocultos do LEGO EV3
* **Diagnóstico:** Apesar de o barramento de potência do EV3 fornecer `5V`, medições diretas com multímetro durante o tráfego de dados comprovaram que as linhas digitais (`TX/RX` e `SDA/SCL`) operam nativamente em **3.3V** devido aos *pull-ups* internos do processador ARM9. Conversores bidirecionais de 5V distorciam a onda quadrada; a conexão direta em 3.3V com GND comum estabilizou a comunicação imediatamente.

### Desafio 6.3: Mapeamento de Barramento na OpenMV H7 R2
* **Solução:** Análise do esquemático STM32 da placa revelou que os pinos superiores **P7 (SCL)** e **P8 (SDA)** respondem ao canal **`I2C(4)`** (e não `I2C(2)`), viabilizando a leitura em `400 kHz` do sensor laser **VL53L1X**.

---

## 🔄 7. Evolução das Plataformas

| Fase | Hardware | Comunicação com EV3 | Depuração | Resultado |
| :--- | :--- | :--- | :--- | :--- |
| **1** | ESP32-CAM (AI-Thinker) | Ainda não havia comunicação com EV3, foi uma fase para testes do modelo de IA | Monitor Serial | ~1.5 FPS; gargalo térmico e de pinagem. |
| **2** | ESP32-S3-CAM N16R8 (OV5640) | **I2C Slave Dual-Core (Bloco Dexter Industries EV3-G)** | `visualizador.py` (OTG) | ~7 FPS reais; suscetível a ruído eletromagnético dos motores no barramento I2C e qualidade da câmera ruim para identificar esferas de média a longa a distância. |
| **3 (Final)** | **OpenMV Cam H7 R2 + VL53L1X** | **UART Emulado LPF2 (`AutoID: 85` — Bloco OFDL EV3-G)** | **OpenMV IDE (Framebuffer nativo)** | **Comunicação blindada, fusão X/Y/Z em tempo real e estabilidade total na Nacional.** |

---

## 📡 8. Fusão de Sensores e Payload Dinâmico no EV3-G

O bloco customizado da OpenMV (**OFDL**) no **LEGO Mindstorms EV3-G** possui saídas fixas (`X, Y, W, H`). Inspecionando o arquivo de definição **`blocks.xml`**, verificou-se que o pino **`W` (Width)** opera como ponto flutuante de 32 bits (`DataType="Single"`), sem trava de limite de 8 bits (`255`).

Com isso, o script `main.py` realiza a **injeção dinâmica de payload** no vetor de 8 posições (`LPF2.DATA16`) enviado via UART ao EV3:

| Índice | Pino no Bloco EV3-G | Dado Enviado (Esferas FOMO) | Dado Enviado (Triângulos LAB) |
| :--- | :--- | :--- | :--- |
| `0` | **X** | Centroide `center_x` da esfera | `0` (sinalizador de parede/triângulo) |
| `1` | **Y** | Centroide `center_y` da esfera | Centroide `cy` do blob |
| `2` | **W** | **Distância real em mm (`VL53L1X`)** | **Distância real em mm (`VL53L1X`)** |
| `3` | **H** | Altura `h` da detecção | Centroide horizontal `cx` do blob |
| `4` | **ID** | `1` (Prata) / `2` (Preta) | `3` (Vermelho) / `4` (Verde) |
| `5` | **Status** | `1` (Alvo ativo) / `7` (Vazio) | `1` (Alvo ativo) / `7` (Vazio) |


## 🏆 9. Resultados na Etapa Nacional (OBR 2026) e Evolução Projetada

**Cronograma de Desenvolvimento Relâmpago**

• 29/08/2026 — Etapa Estadual: Competição utilizando apenas arquitetura LEGO EV3 nativa.
• Meados de Setembro/2026 — Fase ESP32-S3: Início do desenvolvimento do sistema de visão embarcada e barramento I2C Dual-Core com bloco Dexter Industries.
• 02/10/2026 — Chegada da OpenMV Cam H7 R2: Migração para UART LPF2, integração do laser ToF VL53L1X e treinamento do pipeline híbrido (FOMO + Blobs LAB).
• 23/11/2026 — Etapa Nacional: Em menos de 50 dias de desenvolvimento efetivo na câmera definitiva, o sistema foi validado em arena oficial, conquistando o 14º lugar nacional.

**Análise Pós-Competição (O que funcionou vs. Gargalos Físicos)**

• Sucesso da Visão e Integração (100% de Eficiência): Em todas as entradas na área de resgate, a OpenMV Cam H7 R2 detectou todas as vítimas prateadas a distâncias superiores a 40 cm, comunicando-se sem falhas via UART com o bloco EV3-G. Devido às limitações de processamento da H7 R2 rodando FOMO, utilizou-se uma estratégia de varredura incremental (pequenos giros seguidos de pausas de 8 ms para estabilização e inferência), garantindo leitura limpa sem motion blur.
• Gargalo Mecânico (Diferença de Massa: 10g vs. 80g): Durante os treinos na escola, os testes foram realizados com esferas de 10g, enquanto na arena oficial da Nacional as vítimas metálicas pesavam 80g (8× mais pesadas). O braço de alavanca da garra e da caçamba não possuía redução de engrenagens suficiente para vencer esse torque adicional, causando travamentos na elevação e no despejo das vítimas já capturadas.
• Gargalo na Pista (Sensores de Cor vs. Redutores): A ausência de pistas completas com redutores de velocidade durante os treinos somada à limitação dos sensores de cor nativos para seguimento de linha gerou acúmulo de penalidades na pista antes do resgate.

**Arquitetura de Próxima Geração (Visão Futura do Projeto)**

Com base nos dados coletados na Etapa Nacional, foi desenhada uma arquitetura de segunda geração para superar os gargalos mecânicos, de latência e de processamento:
1. Migração para LEGO SPIKE Prime + Pybricks (Python): Substituição do EV3-G (sujeito a travamentos em programas extensos) por dois Hubs SPIKE Prime rodando Pybricks a 1.000 Hz, oferecendo menor peso, maior compactação mecânica e comunicação UART nativa de alta velocidade.
2. Seguidor de Linha PD com Matriz de 8 LEDs IR (Anton's Mindstorms): Substituição dos sensores de cor na leitura da linha por uma barra infravermelha de 8 canais operando sob controle PD contínuo, eliminando paradas bruscas e sensibilidade à iluminação do ginásio.
3. Visão Neural de Alta Velocidade (OpenMV AE3 + YOLO INT8): Evolução da H7 R2 para a OpenMV AE3 (sensor Global Shutter, NPU Arm Ethos-U55 e sensor ToF multizona 8×8 integrado), permitindo executar modelos YOLO quantizados em movimento contínuo, sem necessidade de pausas de 8 ms durante o giro.
4. Redimensionamento de Torque: Dedicação de um Hub secundário exclusivo para os atuadores de resgate com caixa de redução de alto torque projetada para cargas acima de 80g.

## 🙏 10. Créditos, Ferramentas e Referências Técnicas

Este projeto foi construído sobre ferramentas open-source da comunidade de robótica educacional e adaptadas para fusão de sensores e TinyML em competição:
• OFDL (Open Future Development Lab): Pelo desenvolvimento do bloco customizado OpenMV para LEGO EV3-G (blocks.xml), do script base main.py e da estrutura de comunicação serial UART/LPF2 que serviram de base para todas as modificações de injeção dinâmica do eixo Z (ToF VL53L1X) e pipeline híbrido FOMO + LAB.
• Tufts University (CEEO) & Anthony Hsu: Pelo desenvolvimento original da biblioteca LPF2.py (emulação do aperto de mão elétrico e protocolo LUMP/LPF2 em MicroPython com recuperação automática de NACK).
• Dexter Industries: Pelo bloco I2C customizado para LEGO Mindstorms EV3-G, utilizado na Fase 2 para estabelecer a comunicação via barramento I2C entre o EV3 e a ESP32-S3-CAM atuando como escravo I2C.
• Edge Impulse: Pela plataforma de treinamento e quantização (INT8) dos modelos FOMO (MobileNetV2 0.35) embarcados tanto na ESP32-S3 quanto na OpenMV Cam H7 R2.


