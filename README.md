# 🤖 Visão Computacional Embarcada (TinyML + Fusão de Sensores) no LEGO Mindstorms EV3 — OBR Nível 2

**Projeto de Engenharia Aplicada à Olimpíada Brasileira de Robótica (OBR — Etapa Nacional 2026)**

Arquitetura híbrida de visão artificial (**FOMO + Blobs LAB**) integrada ao sensor laser **ToF VL53L1X**, iluminação ativa controlada por **Arduino Nano** e comunicação serial emulada **LPF2 (UART)** com o **LEGO Mindstorms EV3-G**.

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

* 🥇 **1º Lugar — OBR Estadual Bahia Nível 2 (2025 e 2026)** *(Bicampeã Estadual)*
* 🏆 **Supercampeã — FIRA Bahia 2026**
* 🇧🇷 **14º Lugar Geral — Etapa Nacional OBR 2026** *(Evolução de 5 posições com arquitetura híbrida TinyML + ToF)*
  * 📄 **Avaliação do Pôster Científico (Nacional OBR 2026):** 36 / 36 pontos (Nota Máxima — 100%)
  * 📘 **Avaliação do Relatório Técnico (Nacional OBR 2026):** 93 / 96 pontos (96,9% de aproveitamento)
* 🇧🇷 **19º Lugar Geral — Etapa Nacional OBR 2025** *(Estreia nacional com arquitetura LEGO EV3 pura)*

---

## 📌 Sumário

1. [A Concepção do Projeto](#-1-a-concepção-do-projeto-unindo-a-ia-ao-kit-lego)
2. [Demonstração Prática em Vídeo](#-2-demonstração-prática-em-vídeo)
3. [Arquitetura de Pastas do Repositório](#-3-arquitetura-de-pastas-do-repositório)
4. [Engenharia de Hardware, Óptica e Iluminação Ativa](#️-4-engenharia-de-hardware-óptica-e-iluminação-ativa)
5. [Engenharia de Software, TinyML (3.400 Fotos) e Visão Clássica](#-5-engenharia-de-software-tinyml-3400-fotos-e-visão-clássica)
6. [Engenharia Eletrônica e Protocolos (LPF2 / I2C)](#-6-engenharia-eletrônica-e-protocolos-lpf2--i2c)
7. [Evolução das Plataformas (ESP32-CAM → ESP32-S3 → OpenMV H7 R2)](#-7-evolução-das-plataformas)
8. [Fusão de Sensores e Payload Dinâmico no EV3-G](#-8-fusão-de-sensores-e-payload-dinâmico-no-ev3-g)
9. [Resultados na Etapa Nacional (OBR 2026) e Evolução Projetada](#-9-resultados-na-etapa-nacional-obr-2026-e-evolução-projetada)
10. [Créditos, Ferramentas e Referências Técnicas](#-10-créditos-ferramentas-e-referências-técnicas)

---

## 💡 1. A Concepção do Projeto: Unindo a IA ao Kit LEGO

* **O Problema:** O kit LEGO Mindstorms EV3 oferece excelente robustez mecânica para locomoção na pista da OBR; porém, seus sensores nativos são insuficientes para a arena de resgate (Nível 2): exigem proximidade extrema, sofrem forte interferência da iluminação dos ginásios e não detectam objetos tridimensionais (esferas prateadas e pretas) à distância.
* **A Meta Estratégica:** Desenvolver um sistema de visão embarcada rodando redes neurais localmente (TinyML / FOMO) aliado a um sensor de distância a laser (ToF), eliminando a "varredura cega" e guiando o robô LEGO de forma preditiva até as vítimas e áreas de descarte.

---

## 🎥 2. Demonstração Prática em Vídeo

* **Vídeo 1 — Visão Computacional em Tempo Real (OpenMV IDE):** Framebuffer da OpenMV Cam H7 R2 executando o modelo FOMO e rastreando simultaneamente os centroides das esferas prata e preta.
* **Vídeo 2 — Resgate Autônomo Guiado por IA + Laser ToF:** Sequência completa na arena: busca rotacional, centralização no eixo X, aproximação guiada pelo sensor ToF (pino `W` do EV3-G), recuo de segurança e acionamento da garra.

---

## 📂 3. Arquitetura de Pastas do Repositório

```text
obr
