# OpenMV H7 R2 (Firmware v5.0.1) - Validação Pós-Nacional (Dez/2026)
# Autor: João Inácio Barros Ferreira (Equipe TECFLOR)
# Pipeline: Rastreamento de Contorno (min_corners) + Verdes OBR via UART Direta (115200 bps)

import csi
import time
import utime
import gc
from machine import UART

# --- 1. THRESHOLDS LAB CALIBRADOS ---
THRESHOLD_LINHA      = (0, 20, -18, 18, -18, 18)
THRESHOLD_PRETO_DURO = (0, 20, -18, 18, -18, 18)
THRESHOLD_VERDE      = (25, 85, -52, -12, -15, 18)

# --- 2. REGIÕES DE INTERESSE ---
ROI_LINHA = (20, 10, 120, 100)

ROI_VERDE = (10, 45, 140, 70)
GATILHO_Y_VERDE = 50
TEMPO_ESPERA_DUPLO_MS = 60
TRAVA_ID_VERDE_MS = 250

# --- 3. IDs ENVIADOS PARA O EV3 ---
ID_SEM_LINHA   = 0
ID_COM_LINHA   = 1
ID_VERDE_ESQ   = 3
ID_VERDE_DIR   = 4
ID_VERDE_DUPLO = 5

csi0 = csi.CSI()
csi0.reset()
csi0.pixformat(csi.RGB565)
csi0.framesize(csi.QQVGA) # 160x120
csi0.hmirror(True)
csi0.vflip(True)
csi0.snapshot(time=2000)

csi0.auto_gain(False)
csi0.auto_whitebal(False)

uart = UART(3, 115200)

tempo_primeiro_verde = 0
lado_pendente = 0
id_travado = 0
tempo_inicio_trava = 0


def eh_verde_valido(img, b):
    if b.cy < GATILHO_Y_VERDE:
        return False

    y_abaixo = b.y + b.h + 2
    if y_abaixo < 114:
        altura_teste = min(120 - y_abaixo, 12)
        roi_teste = (b.x, y_abaixo, b.w, altura_teste)
        preto_abaixo = img.find_blobs([THRESHOLD_PRETO_DURO], roi=roi_teste, pixels_threshold=60)
        if preto_abaixo:
            return False

    return True


while True:
    img = csi0.snapshot()
    agora = utime.ticks_ms()

    # 1. --- DETECÇÃO DA LINHA INTEIRA ---
    img.draw_rectangle(ROI_LINHA, color=(180, 180, 180))
    blobs = img.find_blobs([THRESHOLD_LINHA], roi=ROI_LINHA, pixels_threshold=350, area_threshold=350, merge=False)

    centro_linha_atual = 80
    correcao = 0
    id_atual = ID_SEM_LINHA

    if blobs:
        maior = max(blobs, key=lambda b: b.pixels)
        cantos = maior.min_corners
        img.draw_edges(cantos, color=(0, 120, 255), thickness=2)

        # Base onde a fita entra perto do robô
        y_base = max(10, maior.y + maior.h - 18)
        roi_base = (maior.x, y_base, maior.w, min(18, 120 - y_base))
        blobs_base = img.find_blobs([THRESHOLD_LINHA], roi=roi_base, pixels_threshold=20, merge=True)
        base_x = blobs_base[0].cx if blobs_base else maior.cx

        # Topo onde a fita sai lá na frente
        roi_topo = (maior.x, maior.y, maior.w, min(25, maior.h))
        blobs_topo = img.find_blobs([THRESHOLD_LINHA], roi=roi_topo, pixels_threshold=20, merge=True)

        if blobs_topo:
            topo_blob = blobs_topo[0]
            if topo_blob.w > 35:
                if maior.cx <= base_x:
                    ponta_x = topo_blob.x + 8               # Extremidade esquerda da curva
                else:
                    ponta_x = topo_blob.x + topo_blob.w - 8 # Extremidade direita da curva
            else:
                ponta_x = topo_blob.cx
        else:
            ponta_x = maior.cx

        alvo_x = int((ponta_x * 0.75) + (maior.cx * 0.25))
        centro_linha_atual = maior.cx

        img.draw_line((base_x, maior.y + maior.h, alvo_x, maior.y + 10), color=(255, 0, 0), thickness=2)

        erro = alvo_x - 80

        if abs(erro) <= 4:
            correcao = 0
        else:
            sinal = 1 if erro > 0 else -1
            erro_util = abs(erro) - 4
            correcao = sinal * int(erro_util * 3.5)

        correcao = max(-100, min(100, correcao))
        id_atual = ID_COM_LINHA

    # 2. --- DETECÇÃO DOS MARCADORES VERDES ---
    blobs_verdes = img.find_blobs([THRESHOLD_VERDE], roi=ROI_VERDE, pixels_threshold=200, area_threshold=150, merge=False)
    verdes_esq = 0
    verdes_dir = 0

    for b in blobs_verdes:
        img.draw_rectangle(b.rect, color=(0, 255, 0))
        if eh_verde_valido(img, b):
            if b.cx < centro_linha_atual:
                verdes_esq += 1
            else:
                verdes_dir += 1

    if id_travado != 0 and utime.ticks_diff(agora, tempo_inicio_trava) < TRAVA_ID_VERDE_MS:
        if verdes_esq > 0 and verdes_dir > 0:
            id_travado = ID_VERDE_DUPLO
        id_atual = id_travado
    else:
        id_travado = 0
        if verdes_esq > 0 and verdes_dir > 0:
            id_travado = ID_VERDE_DUPLO
            tempo_inicio_trava = agora
            id_atual = id_travado
            lado_pendente = 0
        elif verdes_esq > 0 or verdes_dir > 0:
            lado_detectado = ID_VERDE_ESQ if verdes_esq > 0 else ID_VERDE_DIR
            if lado_pendente == 0:
                lado_pendente = lado_detectado
                tempo_primeiro_verde = agora
            elif utime.ticks_diff(agora, tempo_primeiro_verde) >= TEMPO_ESPERA_DUPLO_MS:
                id_travado = lado_pendente
                tempo_inicio_trava = agora
                id_atual = id_travado
                lado_pendente = 0
        else:
            lado_pendente = 0

    # 3. --- ENVIO DIRETO POR UART A ~75 FPS ---
    uart.write("%d,%d\n" % (id_atual, correcao))

    gc.collect()
    utime.sleep_ms(1)
