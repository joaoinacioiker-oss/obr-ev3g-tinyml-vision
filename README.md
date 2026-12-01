# 🤖 Visão Computacional Embarcada (TinyML + Fusão de Sensores) no LEGO Mindstorms EV3 — OBR Nível 2

> **Projeto de Engenharia Aplicada à Olimpíada Brasileira de Robótica (OBR — Etapa Nacional 2026)**  
> Arquitetura híbrida de visão artificial (**FOMO + Blobs LAB**) integrada ao sensor laser **ToF VL53L1X**, iluminação ativa controlada por **Arduino Nano** e comunicação serial emulada **LPF2 (UART)** com o **LEGO Mindstorms EV3-G**.

---

## 🏅 Sobre a Equipe TECFLOR & Conquistas

* **Equipe:** TECFLOR — Nível 2
* **Instituição:** Escola Flordenice da Costa (Simões Filho — Bahia, Brasil)
* **Integrantes e Responsabilidades:**
  * **João Inácio Barros Ferreira** — Capitão e Programador Principal, autor deste repositório (Arquitetura EV3-G, TinyML/FOMO com dataset de 3.400 imagens, protocolo UART LPF2, fusão ToF VL53L1X e matriz de iluminação controlada).
  * **Rian Davi Fernandes Nascimento** — Construtor Principal e Projetista CAD (Modelagem Studio 2.0 / 3D do envoltório deslizante, jantes engrenadas, esteiras em PETG, garra cilíndrica e caçamba basculante).
  * **Giovana Daltro Brandão** — Segunda Construtora (Montagem mecânica das esteiras 3D com borrachas denteadas em X, ajustes de tolerância e análise de campo).
  * **Pedro Lucas Daltro Brandão** — Segundo Programador (Lógica de desvio de obstáculos com ToF + ultrassônicos laterais e calibração fina das transições de cor).

### Histórico de Títulos e Avaliações Oficiais
* 🥇 **1º Lugar — OBR Estadual Bahia Nível 2 (2025 e 2026)** (Bicampeã Estadual)
* 🏆 **Supercampeã — FIRA Bahia 2026**
* 🇧🇷 **14º Lugar Geral — Etapa Nacional OBR 2026** (Evolução de 5 posições com arquitetura híbrida TinyML + ToF)
  * 📄 **Avaliação do Pôster Científico (Nacional OBR 2026):** **36 / 36 pontos** (Nota Máxima — 100%)
  * 📘 **Avaliação do Relatório Técnico (Nacional OBR 2026):** **93 / 96 pontos** (96,9% de aproveitamento)
* 🇧🇷 **19º Lugar Geral — Etapa Nacional OBR 2025** (Estreia nacional com arquitetura LEGO EV3 pura)

---
## 📌 Sumário
1. [A Concepção do Projeto](#-1-a-concepção-do-projeto-unindo-a-ia-ao-kit-lego)
2. [Demonstração Prática em Vídeo](#-2-demonstração-prática-em-vídeo)
3. [Arquitetura de Pastas do Repositório](#-3-arquitetura-de-pastas-do-repositório)
4. [Engenharia de Hardware, Óptica e Iluminação Ativa](#-4-engenharia-de-hardware-óptica-e-iluminação-ativa)
5. [Engenharia de Software, TinyML (3.400 Fotos) e Visão Clássica](#-5-engenharia-de-software-tinyml-3400-fotos-e-visão-clássica)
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
* **[Vídeo 2 — Resgate Autônomo Guiado por IA + Laser ToF](https://youtu.be/Z6euMkc24_0):** Sequência completa na arena: busca rotacional, centralização no eixo X, aproximação guiada pelo sensor ToF (pino W do EV3-G), recuo de segurança e acionamento da garra.

---

## 📂 3. Arquitetura de Pastas do Repositório

```text
obr-ev3g-tinyml-vision/
├── README.md                                       # Documentação completa de engenharia (este arquivo)
├── openmv_h7_r2/                                   # Versão Final (Etapa Nacional OBR 2026) — Protocolo UART LPF2
│   ├── main.py                                     # Pipeline híbrido: FOMO + Blobs LAB + ToF VL53L1X + LPF2 (baseado na OFDL)
│   ├── LPF2.py                                     # Biblioteca de emulação UART LEGO (Tufts CEEO / Anthony Hsu / OFDL)
│   ├── ei-model.tflite                             # Rede neural FOMO MobileNetV2 0.35 (96x96) quantizada
│   └── ei-model.txt                                # Rótulos das classes (prata / preta)
├── esp32_s3_cam/                                   # Fase 2 — Protocolo I2C (Bloco Dexter Industries EV3-G)
│   ├── main.cpp                                    # Inferência FOMO + Slave I2C Dual-Core (FreeRTOS)
│   ├── visualizador.py                             # Framebuffer remoto em Python/OpenCV + coleta de dataset
│   ├── coletor_fotos.cpp                           # Firmware ESP32-S3 para captura periódica 240x240 via Serial
│   ├── salvar_fotos_serial.py                      # Receptor Python para reconstruir e salvar os JPEGs no PC
│   └── lib/
│       └── S3_inferencing.zip                      # Biblioteca C++ do modelo FOMO exportada pelo Edge Impulse
├── esp32_cam_legado/                               # Fase 1 — Protótipo inicial AI-Thinker ESP32-CAM (UART)
│   ├── main.cpp                                    # Inferência FOMO 96x96 + Serial UART
│   └── lib/
│       └── champion_inferencing.zip                # Biblioteca C++ do modelo FOMO inicial
└── docs/
    ├── relatorio-tecnico-obr-nacional-2026.pdf     # Relatório Técnico Oficial (15 páginas — Engenharia, CAD, Fluxogramas e Esquema Elétrico)
    ├── poster-cientifico-obr-nacional-2026.pdf     # Pôster Técnico apresentado na Etapa Nacional OBR 2026
    └── guia-trocar-modelo-fomo-esp32s3.pdf         # Manual técnico de deploy Edge Impulse + PlatformIO
```

---

## 🛠️ 4. Engenharia de Hardware, Óptica e Iluminação Ativa

### Desafio 4.1: Limitações da ESP32-CAM e Superaquecimento por Compartilhamento de Pinos
* **Problema:** Os primeiros testes com a AI-Thinker ESP32-CAM operavam no limite dos núcleos (~1.5 FPS) e compartilhavam o pino de clock com o LED Flash frontal, gerando aquecimento excessivo e ruído térmico na imagem.
* **Solução:** Migração para a **ESP32-S3-CAM N16R8** (Xtensa LX7 com aceleração vetorial **ESP-NN** e câmera OV5640), derrubando a inferência isolada de `614 ms` para `90–115 ms` (`~7 FPS` reais considerando captura JPEG + conversão RGB888 + inferência FOMO) e isolando completamente o barramento dos GPIOs.

### Desafio 4.2: Reflexo Especular da Esfera Prata e Erro de Escala
* **Problema:** A esfera prata atua como um espelho esférico perfeito, refletindo o ambiente ao redor. Além disso, modelos **FOMO** retornam apenas o **centroide `(x, y)`** (sem *bounding box* real de largura/altura), tornando impossível estimar distância apenas pelo tamanho visual.
* **Solução:** Substituição do sensor ultrassônico frontal (volumoso, `55 × 50 × 35 mm` e sujeito a falsos positivos laterais) pelo **Sensor Laser ToF VL53L1X** (`4,9 × 2,5 × 1,56 mm`, cone de visão fechado), que também liberou espaço no chassi para o motor médio da garra cilíndrica. A IA assume estritamente os eixos **X e Y**, enquanto o laser ToF mede o **eixo Z** em milímetros.

### Desafio 4.3: Iluminação Ativa Controlada (Matriz LED + Arduino Nano)
* **Problema:** Reflexos e sombras dos ginásios alteravam a aparência dos triângulos e das esferas mesmo com balanço de branco e ganho automático ativados.
* **Solução:** Instalação de uma matriz frontal de 8 LEDs RGB (**ELECFREAKS PlanetX LED - Rainbow**) configurada em luz branca de intensidade fixa, controlada por um **Arduino Nano V3** (com divisor resistivo de `1 kΩ` e `2,2 kΩ` na linha de dados) e alimentada por um circuito dedicado com células **Li-ion NCR18650B** reguladas a `3.3V`, garantindo iluminação constante sem sobrecarregar os Hubs EV3.

### Desafio 4.4: Montagem Óptica Invertida e Recorte de Janela (ROI)
* **Solução:** Para aproximar a lente do solo e reduzir a área de fundo analisada, a **OpenMV Cam H7 R2** foi montada fisicamente invertida (de cabeça para baixo) no chassi, aplicando correção nativa por hardware via `csi0.hmirror(True)`, `csi0.vflip(True)` e recorte de janela `csi0.window((96, 70, 320, 240))`.

---

## 🧠 5. Engenharia de Software, TinyML (3.400 Fotos) e Visão Clássica

### Desafio 5.1: Escalonamento do Dataset para 3.400 Fotos e Otimização de Memória RAM
* **Problema:** Na OpenMV Cam H7 R2, tentar rodar o modelo **FOMO MobileNetV2 0.35** em resolução `128 × 128` estourava a memória RAM disponível (`MemoryError: Failed to allocate tensors`). Já a versão reduzida `MobileNetV2 0.1` em `128 × 128` operava a `12 FPS`, porém falhava na detecção de esferas distantes e sob iluminação variável.
* **Solução:** Expansão e rotulagem manual do dataset no Edge Impulse para **3.400 imagens reais** (combinando diferentes ângulos, distâncias, reflexos e fundos vazios para evitar *overfitting*), treinando o **FOMO MobileNetV2 0.35 em `96 × 96` pixels**. Essa configuração coube perfeitamente na SRAM da H7 R2, elevando a taxa para **14–18 FPS estáveis** com altíssima precisão de detecção.

### Desafio 5.2: Arquitetura Híbrida (FOMO + Visão Clássica LAB)
* **Problema:** Tentativas de usar apenas visão clássica (`find_blobs` + `find_circles`) falharam na esfera prata porque seus reflexos geravam histogramas idênticos aos da lona branca/cinza. Por outro lado, treinar classes grandes de paredes na rede neural consumia memória e reduzia o FPS.
* **Solução:** Pipeline híbrido simultâneo na **OpenMV Cam H7 R2**:
  1. **TinyML (FOMO 96×96):** Processa exclusivamente as esferas (**Prata** e **Preta**) com alta resiliência a reflexos (`14–18 FPS` reais na OpenMV IDE).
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
| **1** | ESP32-CAM (AI-Thinker) | UART Serial | Monitor Serial | ~1.5 FPS; gargalo térmico e de pinagem. |
| **2** | ESP32-S3-CAM N16R8 (OV5640) | **I2C Slave Dual-Core (Bloco Dexter Industries EV3-G)** | `visualizador.py` (OTG) | ~7 FPS reais (90–115 ms IA); suscetível a ruído eletromagnético dos motores no barramento I2C. |
| **3 (Final)** | **OpenMV Cam H7 R2 + VL53L1X** | **UART Emulado LPF2 (`AutoID: 85` — Bloco OFDL EV3-G)** | **OpenMV IDE (Framebuffer nativo)** | **14–18 FPS reais, comunicação blindada, fusão X/Y/Z em tempo real e estabilidade total na Nacional.** |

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

---

## 🏆 9. Resultados na Etapa Nacional (OBR 2026) e Evolução Projetada

### Cronograma de Desenvolvimento Relâmpago
* **29/08/2026 — Etapa Estadual (Bahia):** Conquista do **1º Lugar Estadual** utilizando arquitetura LEGO EV3 nativa (2 Hubs em Daisy Chaining, HSVL OFDL e esteiras 3D).
* **03/09/2026 a 20/09/2026 — Fase ESP32-S3:** Início do desenvolvimento do sistema de visão embarcada e barramento I2C Dual-Core com bloco Dexter Industries.
* **02/10/2026 — Chegada da OpenMV Cam H7 R2:** Migração para UART LPF2, integração do laser ToF VL53L1X, matriz de LEDs com Arduino Nano (`26/10/2026`) e treinamento do dataset de **3.400 fotos** (FOMO 0.35 96×96 + Blobs LAB).
* **23/11/2026 — Etapa Nacional:** Em **menos de 50 dias** de desenvolvimento efetivo na câmera definitiva, o sistema foi validado em arena oficial, conquistando o **14º lugar nacional**.

### Análise Pós-Competição (O que funcionou vs. Gargalos Físicos)
* **Sucesso da Visão e Integração (100% de Eficiência):** Em todas as entradas na área de resgate, a OpenMV Cam H7 R2 detectou **todas as vítimas prateadas a distâncias superiores a 40 cm**, comunicando-se sem falhas via UART com o bloco EV3-G. Devido às limitações de processamento da H7 R2 rodando FOMO (`14–18 FPS`), utilizou-se uma estratégia de varredura incremental (pequenos giros seguidos de pausas de `8 ms` para estabilização e inferência), garantindo leitura limpa sem *motion blur*.
* **Gargalo Mecânico (Diferença de Massa: 10g vs. 80g):** Durante os treinos na escola, os testes foram realizados com esferas de **10g**, enquanto na arena oficial da Nacional as vítimas metálicas pesavam **80g** (8× mais pesadas). O braço de alavanca da garra e da caçamba não possuía redução de engrenagens suficiente para vencer esse torque adicional, causando travamentos na elevação e no despejo das vítimas já capturadas.
* **Gargalo na Pista (Sensores de Cor vs. Redutores):** A ausência de pistas completas com redutores de velocidade durante os treinos somada à limitação dos sensores de cor nativos para seguimento de linha gerou acúmulo de penalidades na pista antes do resgate.

### Arquitetura de Próxima Geração (Visão Futura do Projeto)
Com base nos dados coletados na Etapa Nacional, foi desenhada uma arquitetura de segunda geração para superar os gargalos mecânicos, de latência e de processamento:

1. **Migração para LEGO SPIKE Prime + Pybricks (Python):** Substituição do EV3-G (sujeito a travamentos em programas extensos) por dois Hubs **SPIKE Prime** rodando **Pybricks** a `1.000 Hz`, oferecendo menor peso, maior compactação mecânica e comunicação UART nativa de alta velocidade.
2. **Seguidor de Linha PD com Matriz de 8 LEDs IR (Anton's Mindstorms):** Substituição dos sensores de cor na leitura da linha por uma barra infravermelha de 8 canais operando sob controle **PD contínuo**, eliminando paradas bruscas e sensibilidade à iluminação do ginásio.
3. **Visão Neural de Alta Velocidade (OpenMV AE3 + YOLO INT8):** Evolução da H7 R2 para a **OpenMV AE3** (sensor *Global Shutter*, NPU Arm Ethos-U55 e sensor ToF multizona 8×8 integrado), permitindo executar modelos **YOLO quantizados** em movimento contínuo, sem necessidade de pausas de `8 ms` durante o giro.
4. **Redimensionamento de Torque:** Dedicação de um Hub secundário exclusivo para os atuadores de resgate com caixa de redução de alto torque projetada para cargas acima de `80g` ou estruturas que impedissem que as vítimas criassem uma alavanca muito grande.

---

## 🙏 10. Créditos, Ferramentas e Referências Técnicas

Este projeto foi construído sobre ferramentas *open-source* da comunidade de robótica educacional e adaptadas para fusão de sensores e TinyML em competição:

* **OFDL (Open Future Development Lab):** Pelo desenvolvimento do bloco customizado **OpenMV para LEGO EV3-G** (`blocks.xml`), do bloco de controle **PD**, dos blocos **HSVL / Toolbox (Normalize)**, do script base `main.py` e da estrutura de comunicação serial UART/LPF2 que serviram de base para as modificações de injeção dinâmica do eixo Z (ToF VL53L1X) e pipeline híbrido FOMO + LAB.
* **Tufts University (CEEO) & Anthony Hsu:** Pelo desenvolvimento original da biblioteca **`LPF2.py`** (emulação do aperto de mão elétrico e protocolo LUMP/LPF2 em MicroPython com recuperação automática de *NACK*).
* **Dexter Industries:** Pelo bloco **I2C customizado para LEGO Mindstorms EV3-G**, utilizado na Fase 2 para estabelecer a comunicação via barramento I2C entre o EV3 e a ESP32-S3-CAM atuando como escravo I2C.
* **Edge Impulse:** Pela plataforma de treinamento e quantização (INT8) dos modelos **FOMO (MobileNetV2 0.35)** com o dataset de **3.400 imagens** embarcados tanto na ESP32-S3 quanto na OpenMV Cam H7 R2.
