# 🤖 Visão Computacional Embarcada (TinyML + Fusão de Sensores) no LEGO Mindstorms EV3 — OBR Nível 2

> **Projeto de Engenharia Idealizado e Desenvolvido por João Inácio Barros Ferreira**  
> **Aplicação na Olimpíada Brasileira de Robótica (OBR — Etapa Nacional 2026)**  
> Arquitetura híbrida de visão artificial (**FOMO + Blobs LAB**) integrada ao sensor laser **ToF VL53L1X**, iluminação ativa controlada por **Arduino Nano** e comunicação serial emulada **LPF2 (UART)** com o **LEGO Mindstorms EV3-G** — acompanhado de estudo experimental pós-Nacional em **Pybricks 4.1.3**.

---

## 🏅 Autoria, Equipe TECFLOR & Conquistas

* **Idealizador, Autor do Repositório e Programador Principal:** **João Inácio Barros Ferreira**
  * Responsável pela concepção original de trazer visão computacional embarcada (TinyML / FOMO) e sensores a laser para o ecossistema LEGO EV3 da equipe, apresentando a arquitetura aos colegas e ao técnico da escola, além do desenvolvimento integral da arquitetura EV3-G, treinamento do dataset de 3.400 imagens, protocolo UART LPF2, fusão com o sensor ToF VL53L1X, matriz de iluminação controlada e testes de bancada pós-Nacional em Pybricks.
* **Equipe:** TECFLOR — Nível 2
* **Instituição:** Escola Flordenice da Costa (Simões Filho — Bahia, Brasil)
* **Demais Integrantes e Contribuições na Equipe:**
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

### Parte I — Projeto Competitivo Oficial (Etapa Nacional OBR 2026)
1. [A Concepção do Projeto: Unindo a IA ao Kit LEGO](#-1-a-concepção-do-projeto-unindo-a-ia-ao-kit-lego)
2. [Demonstração Prática em Vídeo (Nacional 2026)](#-2-demonstração-prática-em-vídeo-nacional-2026)
3. [Arquitetura de Pastas do Repositório](#-3-arquitetura-de-pastas-do-repositório)
4. [Engenharia de Hardware, Óptica e Iluminação Ativa](#-4-engenharia-de-hardware-óptica-e-iluminação-ativa)
5. [Engenharia de Software, TinyML (3.400 Fotos) e Visão Clássica](#-5-engenharia-de-software-tinyml-3400-fotos-e-visão-clássica)
6. [Engenharia Eletrônica e Protocolos (LPF2 / I2C)](#-6-engenharia-eletrônica-e-protocolos-lpf2--i2c)
7. [Evolução das Plataformas até a Nacional](#-7-evolução-das-plataformas-até-a-nacional)
8. [Fusão de Sensores e Payload Dinâmico no EV3-G](#-8-fusão-de-sensores-e-payload-dinâmico-no-ev3-g)
9. [Resultados na Etapa Nacional (OBR 2026) e Análise Técnica](#-9-resultados-na-etapa-nacional-obr-2026-e-análise-técnica)

### Parte II — Pesquisa Pós-Competição & Legado (Dezembro/2026)
10. [Validação Experimental Pós-Nacional: Pybricks 4.1.3 + UART Direta](#-10-validação-experimental-pós-nacional-pybricks-413--uart-direta)
11. [Arquitetura de Próxima Geração (Visão Futura)](#-11-arquitetura-de-próxima-geração-visão-futura)
12. [Créditos, Ferramentas e Referências Técnicas](#-12-créditos-ferramentas-e-referências-técnicas)

---

# PARTE I — PROJETO COMPETITIVO OFICIAL (ETAPA NACIONAL OBR 2026)

## 💡 1. A Concepção do Projeto: Unindo a IA ao Kit LEGO

* **Origem da Ideia:** Após a estreia nacional em 2025 com uma arquitetura LEGO EV3 pura, idealizei a incorporação de visão computacional embarcada ao robô da equipe. Estruturei os primeiros protótipos, apresentei a proposta técnica aos colegas da equipe e ao técnico responsável, e conduzi toda a engenharia de integração de hardware, firmware e redes neurais até a Etapa Nacional de 2026.
* **O Problema:** O kit **LEGO Mindstorms EV3** oferece excelente robustez mecânica para locomoção na pista da OBR, porém seus sensores nativos são insuficientes para a arena de resgate (Nível 2): exigem proximidade extrema, sofrem forte interferência da iluminação dos ginásios e não detectam objetos tridimensionais (esferas prateadas e pretas) a distância.
* **A Meta Estratégica:** Desenvolver um sistema de visão embarcada rodando redes neurais localmente (**TinyML / FOMO**) aliado a um sensor de distância a laser (**ToF**), eliminando a "varredura cega" e guiando o robô LEGO de forma preditiva até as vítimas e áreas de descarte.

---

## 🎥 2. Demonstração Prática em Vídeo (Nacional 2026)

* **[Vídeo 1 — Visão Computacional em Tempo Real (OpenMV IDE)](https://youtu.be/Z7FSEEPfymo):** Framebuffer da OpenMV Cam H7 R2 executando o modelo FOMO e rastreando simultaneamente os centroides das esferas prata e preta.
* **[Vídeo 2 — Resgate Autônomo Guiado por IA + Laser ToF e ida ao Blob verde simulando o triângulo verde da área de resgate](https://youtu.be/Z6euMkc24_0):** Sequência completa na arena: busca rotacional, centralização no eixo X, aproximação guiada pelo sensor ToF (pino W do EV3-G), recuo de segurança e acionamento da garra, giro até encontrar o verde, aproximação até distância predeterminada ser atingida, giro de 180 graus para alinhar a caçamba e parada final.
* 
* ### Protótipos Anteriores (Fases 1 e 2 — ESP32-CAM & ESP32-S3-CAM)
* **[Vídeo A — Fase 1 (AI-Thinker ESP32-CAM): Primeira Inferência FOMO Embarcada e Diferenciação Luminosa](https://youtube.com/shorts/2EckC3P8Gfk):** Primeiro teste funcional rodando a rede neural FOMO localmente e imprimindo no Monitor Serial as classes `PRATA` (LED embutido aceso fixamente) e `PRETA` (LED embutido piscando) com suas respectivas coordenadas `(x, y, w, h)`.
* **[Vídeo B — Fase 2 (ESP32-S3-CAM): Telemetria Serial no VS Code (Confiança, X, Y, W e H)](https://youtu.be/AWAZ3R-6AfM):** Execução do modelo FOMO na ESP32-S3 exibindo em tempo real no terminal do VS Code a classificação do alvo (`Prata` ou `Preta`), índice de confiança e coordenadas `(x, y, w, h)`.
* **[Vídeo C — Fase 2 (ESP32-S3-CAM + EV3): Diferenciação Sonora de Vítimas no Robô](https://youtube.com/shorts/41d46I5w_3M):** Integração embarcada no chassi onde o robô distingue as esferas em tempo real por feedback sonoro dedicado (bipe agudo para vítima preta e bipe grave para vítima prata).
Houve uma confusão na resposta da IA na última esfera preta devido a proximidade com o LED embutido da ESP que alterou a aparência na visão da câmera.
---

## 📂 3. Arquitetura de Pastas do Repositório

```text
obr-ev3g-tinyml-vision/
├── README.md                                       # Documentação completa de engenharia e legado técnico (este arquivo)
├── openmv_h7_r2/                                   # [OFICIAL NACIONAL 2026] Protocolo UART LPF2 + FOMO + ToF
│   ├── main.py                                     # Pipeline híbrido: FOMO + Blobs LAB + ToF VL53L1X + LPF2 (baseado na OFDL)
│   ├── LPF2.py                                     # Biblioteca de emulação UART LEGO (Tufts CEEO / Anthony Hsu / OFDL)
│   ├── ei-model.tflite                             # Rede neural FOMO MobileNetV2 0.35 (96x96) quantizada
│   └── ei-model.txt                                # Rótulos das classes (prata / preta)
├── esp32_s3_cam/                                   # [FASE 2 - PRÉ-NACIONAL] Protocolo I2C (Bloco Dexter Industries EV3-G)
│   ├── main.cpp                                    # Inferência FOMO + Slave I2C Dual-Core (FreeRTOS)
│   ├── visualizador.py                             # Framebuffer remoto em Python/OpenCV + coleta de dataset
│   ├── coletor_fotos.cpp                           # Firmware ESP32-S3 para captura periódica 240x240 via Serial
│   ├── salvar_fotos_serial.py                      # Receptor Python para reconstruir e salvar os JPEGs no PC
│   └── lib/
│       └── S3_inferencing.zip                      # Biblioteca C++ do modelo FOMO exportada pelo Edge Impulse
├── esp32_cam_legado/                               # [FASE 1 - PROTÓTIPO] AI-Thinker ESP32-CAM (UART)
│   ├── main.cpp                                    # Inferência FOMO 96x96 + Serial UART
│   └── lib/
│       └── champion_inferencing.zip                # Biblioteca C++ do modelo FOMO inicial
├── pos_nacional_pybricks/                          # [PESQUISA PÓS-NACIONAL - DEZ/2026] Pybricks 4.1.3 + UART Direta
│   ├── openmv_uart_linha_verdes.py                 # Visão LAB (~75 FPS): extremidade direcional da curva + trava anti-pós-linha
│   └── ev3_pybricks_uart.py                        # Controle das esteiras com rampa Smoothstep via UARTDevice (115200 bps)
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

## 🔄 7. Evolução das Plataformas até a Nacional

| Fase | Hardware | Comunicação com EV3 | Depuração | Resultado |
| :--- | :--- | :--- | :--- | :--- |
| **1** | ESP32-CAM (AI-Thinker) | UART Serial | Monitor Serial | ~1.5 FPS; gargalo térmico e de pinagem. |
| **2** | ESP32-S3-CAM N16R8 (OV5640) | **I2C Slave Dual-Core (Bloco Dexter Industries EV3-G)** | `visualizador.py` (OTG) | ~7 FPS reais (90–115 ms IA); framebuffer não é nativo e lente OV5640 com muito ruído. |
| **3 (Oficial Nacional 2026)** | **OpenMV Cam H7 R2 + VL53L1X** | **UART Emulado LPF2 (`AutoID: 85` — Bloco OFDL EV3-G)** | **OpenMV IDE (Framebuffer nativo)** | **14–18 FPS reais, comunicação blindada, fusão X/Y/Z em tempo real e estabilidade total na Nacional.** |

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

## 🏆 9. Resultados na Etapa Nacional (OBR 2026) e Análise Técnica

### Cronograma até a Etapa Nacional
* **29/08/2026 — Etapa Estadual (Bahia):** Conquista do **1º Lugar Estadual** utilizando arquitetura LEGO EV3 nativa (2 Hubs em Daisy Chaining, HSVL OFDL e esteiras 3D).
* **03/09/2026 a 20/09/2026 — Fase ESP32-S3:** Início do desenvolvimento do sistema de visão embarcada e barramento I2C Dual-Core com bloco Dexter Industries.
* **02/10/2026 — Chegada da OpenMV Cam H7 R2:** Migração para UART LPF2, integração do laser ToF VL53L1X, matriz de LEDs com Arduino Nano (`26/10/2026`) e treinamento do dataset de **3.400 fotos** (FOMO 0.35 96×96 + Blobs LAB).
* **23/11/2026 — Etapa Nacional:** Em **menos de 50 dias** de desenvolvimento efetivo na câmera definitiva, o sistema foi validado em arena oficial, conquistando o **14º lugar nacional** (36/36 no Pôster e 93/96 no Relatório Técnico).

### Análise Pós-Competição (O que funcionou vs. Gargalos Físicos)
* **Sucesso da Visão e Integração (100% de Eficiência):** Em todas as entradas na área de resgate, a OpenMV Cam H7 R2 detectou **todas as vítimas prateadas a distâncias superiores a 40 cm**, comunicando-se sem falhas via UART com o bloco EV3-G. Devido às limitações de processamento da H7 R2 rodando FOMO (`14–18 FPS`), utilizou-se uma estratégia de varredura incremental (pequenos giros seguidos de pausas de `8 ms` para estabilização e inferência), garantindo leitura limpa sem *motion blur*.
* **Gargalo Mecânico (Diferença de Massa: 10g vs. 80g):** Durante os treinos na escola, os testes foram realizados com esferas de **10g**, enquanto na arena oficial da Nacional as vítimas metálicas pesavam **80g** (8× mais pesadas). O braço de alavanca da garra e da caçamba não possuía redução de engrenagens suficiente para vencer esse torque adicional, causando travamentos na elevação e no despejo das vítimas já capturadas.
* **Gargalo na Pista (Sensores de Cor vs. Redutores):** A ausência de pistas completas com redutores de velocidade durante os treinos somada à limitação dos sensores de cor nativos para seguimento de linha gerou acúmulo de penalidades na pista antes do resgate.

---

# PARTE II — PESQUISA PÓS-COMPETIÇÃO & LEGADO (DEZEMBRO/2026)

## 🧪 10. Validação Experimental Pós-Nacional: Pybricks 4.1.3 + UART Direta

> **Nota de Contexto:** Os experimentos desta seção foram realizados **após a Etapa Nacional (01/12/2026)** em bancada na escola, com o objetivo de validar empiricamente as melhorias de software e protocolo propostas para as futuras gerações do robô, utilizando o mesmo hardware físico (**LEGO Mindstorms EV3 + OpenMV Cam H7 R2**).

### 10.1 Comparativo Técnico: EV3-G (`LPF2`) vs. Pybricks 4.1.3 (`UARTDevice`)

| Critério Técnico | Arquitetura Oficial (Nacional 2026) | Arquitetura Experimental (Pós-Nacional) |
| :--- | :--- | :--- |
| **Firmware do EV3** | LEGO EV3-G Oficial (LabVIEW VM) | **Pybricks 4.1.3** (MicroPython em tempo real) |
| **Protocolo Serial** | Emulação LUMP / `LPF2.py` | **UART Direta (`115200 bps` via `UARTDevice`)** |
| **Taxa Efetiva de Comunicação** | `10 Hz` (`100 ms` entre pacotes) | **~75 Hz (`~13 ms` de latência — sincronizado com a câmera)** |
| **Fluxo de Deploy e Debug** | Cabo USB / EV3-G | **Sem fio via Bluetooth RFCOMM (`uv` + `pybricks-cli` no VS Code)** |

### 10.2 Principais Descobertas dos Testes de Bancada (`pos_nacional_pybricks/`)

* **1. Eliminação do Gargalo de Latência (`~8×` mais rápido):**
  * Nos testes em pista real (ladrilhos com curvas de 90°, rotatórias e marcadores verdes), comprovou-se que o protocolo emulado `LPF2` sobre EV3-G limitava a taxa segura a `10 Hz`, fazendo o robô avançar às cegas antes de iniciar o giro nas curvas fechadas. Com o **Pybricks 4.1.3**, cada quadro processado pela OpenMV H7 R2 passou a ser executado quase instantaneamente pelas esteiras.
* **2. Pipeline de Visão e Controle Validado:**
  * **OpenMV H7 R2 (`openmv_uart_linha_verdes.py`):** Rastreamento de contorno (`min_corners`) separando a base de entrada (`roi_base`) e o topo de saída (`roi_topo`). Quando uma curva horizontal de 90° aparece (`topo_blob.w > 35`), o vetor de direção aponta para a extremidade esquerda ou direita com base no deslocamento lateral (`maior.cx` vs. `base_x`), somado à detecção de marcadores verdes com filtro anti-pós-linha (`THRESHOLD_PRETO_DURO`) e sincronização de 60 ms para conversão dupla (`180°`).
  * **EV3 Pybricks (`ev3_pybricks_uart.py`):** Controle diferencial das esteiras com curva de desaceleração progressiva (*Smoothstep* entre `VEL_RETA` e `VEL_CURVA`) e frenagem imediata (`brake()`) ao detectar os IDs dos marcadores verdes (`3`, `4` e `5`).
* **3. Resolução de Deploy Sem Fio no Windows (`pybricks/support#2897`):**
  * Para contornar a limitação conhecida de descoberta Bluetooth Classic (RFCOMM) do EV3 nos navegadores modernos no Windows, configurou-se uma *pipeline* via **`uv` + `pybricks-cli` (`pb`)** integrada diretamente ao **VS Code**, permitindo envio e leitura serial sem cabos.
* **4. Conclusão de Engenharia sobre Arquitetura Híbrida de Pista:**
  * Embora o seguidor de linha por câmera tenha sido validado com sucesso no Pybricks, os testes confirmaram que, para seguimento de linha puro em robôs de esteiras, uma **matriz de 8 LEDs IR (`< 1 ms`) + 2 sensores de cor HSV** oferece imunidade superior a sombras de junção entre ladrilhos e perspectivas de curva — consolidando a recomendação de manter a câmera dedicada exclusivamente à área de resgate.

  * **[Vídeo 3 — Visão Computacional na OpenMV IDE (Seguidor de Linha e Parada no Verde)](https://youtu.be/gNHXhf1h1os):** Framebuffer da OpenMV Cam H7 R2 exibindo o rastreamento de contorno, a linha vetorial de direção e a detecção dos marcadores verdes.
  * **[Vídeo 4 — Teste Prático na Pista: EV3 Pybricks 4.1.3 Seguindo Linha e Parando no Verde (~75 FPS)](https://youtu.be/sz7-Ej-vn1g):** Demonstração do robô percorrendo os ladrilhos via comunicação UART direta (`115200 bps`) sem cabo, com controle *Smoothstep* nas esteiras e frenagem imediata ao detectar o verde.

---

## 🚀 11. Arquitetura de Próxima Geração (Visão Futura)

Com base nos dados coletados na Etapa Nacional e nos experimentos de dezembro de 2026, fica documentada a arquitetura recomendada para a continuidade do projeto:

1. **Controle em Tempo Real com Pybricks (Python):** Adoção definitiva do Pybricks nos Hubs LEGO (EV3 ou SPIKE Prime), eliminando travamentos de blocos gráficos e garantindo comunicação UART de alta velocidade.
2. **Seguidor de Linha PD com Matriz de 8 LEDs IR + 2 Sensores de Cor HSV:** Uso de barra infravermelha de 8 canais para controle **PD contínuo** na linha, mantendo dois sensores de cor dedicados apenas para marcadores verdes, linha vermelha e fita prata.
3. **Visão Neural de Alta Velocidade (OpenMV AE3 + YOLO INT8):** Evolução da H7 R2 para a **OpenMV AE3** (sensor *Global Shutter*, NPU Arm Ethos-U55 e sensor ToF multizona 8×8 integrado), permitindo executar modelos **YOLO quantizados** em movimento contínuo na área de resgate, sem necessidade de pausas de `8 ms` durante o giro.
4. **Redimensionamento de Torque:** Dedicação de um atuador exclusivo para o mecanismo de resgate com caixa de redução de alto torque projetada para cargas acima de `80g`, evitando braços de alavanca longos.

---

## 🙏 12. Créditos, Ferramentas e Referências Técnicas

Este projeto foi construído sobre ferramentas *open-source* da comunidade de robótica educacional e adaptadas para fusão de sensores e TinyML em competição:

* **OFDL (Original Flipped Digital Lab) Robotics Lab Taiwan:** Pelo desenvolvimento do bloco customizado **OpenMV para LEGO EV3-G** (`blocks.xml`), do bloco de controle **PD**, dos blocos **HSVL / Toolbox (Normalize)**, do script base `main.py` e da estrutura de comunicação serial UART/LPF2 que serviram de base para as modificações de injeção dinâmica do eixo Z (ToF VL53L1X) e pipeline híbrido FOMO + LAB.
* **Tufts University (CEEO) & Anthony Hsu:** Pelo desenvolvimento original da biblioteca **`LPF2.py`** (emulação do aperto de mão elétrico e protocolo LUMP/LPF2 em MicroPython com recuperação automática de *NACK*).
* **Dexter Industries:** Pelo bloco **I2C customizado para LEGO Mindstorms EV3-G**, utilizado na Fase 2 para estabelecer a comunicação via barramento I2C entre o EV3 e a ESP32-S3-CAM atuando como escravo I2C.
* **Edge Impulse:** Pela plataforma de treinamento e quantização (INT8) dos modelos **FOMO (MobileNetV2 0.35)** com o dataset de **3.400 imagens** embarcados tanto na ESP32-S3 quanto na OpenMV Cam H7 R2.
* **Pybricks (`pybricks-micropython` & `pybricks-cli`):** Pelo firmware de controle em tempo real utilizado na validação experimental pós-Nacional (v4.1.3) via UART direta e Bluetooth RFCOMM.

---

> *Documentado por **João Inácio Barros Ferreira** — Capitão, Idealizador da Visão Computacional e Programador Principal da Equipe TECFLOR (2025–2026).*
