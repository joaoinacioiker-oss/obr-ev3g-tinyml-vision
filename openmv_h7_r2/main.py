# Edge Impulse - OpenMV FOMO + Blobs LAB + ToF + LPF2 (Correção do Payload dos Blobs)
import csi
import time
import ml
from ml.postprocessing.edgeimpulse import Fomo
import math
import utime
import micropython
import LPF2
import gc
from machine import I2C
from vl53l1x import VL53L1X

MODEL_FROM_ROMFS = True

# --- CONFIGURAÇÃO DOS THRESHOLDS LAB PARA AS PAREDES ---
threshold_vermelho = (7, 70, 12, 50, 4, 30)
threshold_verde = (18, 85, -55, -12, -10, 15)# --- CONFIGURAÇÃO DOS IDs PARA O EV3 ---
ID_EV3_PRATA    = 1
ID_EV3_PRETA    = 2
ID_EV3_VERMELHO = 3
ID_EV3_VERDE    = 4

csi0 = csi.CSI()
csi0.reset()
csi0.pixformat(csi.RGB565)
csi0.framesize(csi.QVGA)

# --- CORTE OTIMIZADO ---
csi0.window((96, 70, 320, 240))

# --- COMANDOS PARA INVERTER A VISÃO ---
csi0.hmirror(True)
csi0.vflip(True)

csi0.snapshot(time=2000)

# --- TRAVAS DE ESTABILIZAÇÃO AUTOMÁTICA ---
csi0.auto_gain(True)
csi0.auto_whitebal(True)

# ==============================================================================
# INICIALIZAÇÃO DO SENSOR LASER TOF VL53L1X NO BARRAMENTO I2C4 (PINOS P7 E P8)
# ==============================================================================
try:
    i2c_tof = I2C(4, freq=400000)
    distance_sensor = VL53L1X(i2c_tof)
    tof_ativo = True
except Exception as e:
    tof_ativo = False

if MODEL_FROM_ROMFS:
    model = ml.Model("/rom/ei-model.tflite", postprocess=Fomo(threshold=0.6))
    labels = model.labels
else:
    model = ml.Model('ei-model.tflite', load_to_fb=True, postprocess=Fomo(threshold=0.6))
    labels = [line.rstrip('\n') for line in open("ei-model.txt")]

print(model)

# ==============================================================================
# INICIALIZAÇÃO DO PROTOCOLO LEGO EV3 LPF2
# ==============================================================================
modes = [
    LPF2.mode('OpenMV-ALL', size = 8, type = LPF2.DATA16, format = '3.0'),
]

lpf2 = LPF2.EV3_LPF2(3, 'P4', 'P5', modes, 85, timer = 4, freq = 5)
lpf2.initialize()

DataToSend = [0, 0, 0, 0, 0, 7, 0, 0] # Inicializado com Estado 7 (Vazio)
colors = [
    (255, 0, 0),
    (0, 255, 0),
    (255, 255, 0),
    (0, 0, 255),
    (255, 0, 255),
    (0, 255, 255),
    (255, 255, 255),
]

clock = time.clock()

while True:
    if not lpf2.connected:
        lpf2.sendTimer.deinit()
        utime.sleep_ms(50)
        lpf2.initialize()
    else:
        clock.tick()
        img = csi0.snapshot()

        objeto_esfera_prata = None
        objeto_esfera_preta = None
        objeto_parede = None
        objeto_final_para_ev3 = None

        # Efetua a leitura de distância a laser síncrona
        distancia_real_mm = 0
        if tof_ativo:
            try:
                distancia_real_mm = distance_sensor.read()
            except Exception:
                distancia_real_mm = 9999

        # 1. --- LOGICA DOS BLOBS (PAREDES / TRIANGULOS) ---
        blobs_vermelhos = img.find_blobs([threshold_vermelho], pixels_threshold=150, area_threshold=150, merge=True)
        blobs_verdes = img.find_blobs([threshold_verde], pixels_threshold=150, area_threshold=150, merge=True)

        if blobs_vermelhos:
            maior_blob = max(blobs_vermelhos, key=lambda b: b.pixels)
            # Primeiro elemento como 0, 'h' substituído pelo 'cx' do blob
            objeto_parede = [0, maior_blob.cy, distancia_real_mm, maior_blob.cx, ID_EV3_VERMELHO, 1, 0, 0]
            img.draw_detection(maior_blob)
        elif blobs_verdes:
            maior_blob = max(blobs_verdes, key=lambda b: b.pixels)
            # Primeiro elemento como 0, 'h' substituído pelo 'cx' do blob
            objeto_parede = [0, maior_blob.cy, distancia_real_mm, maior_blob.cx, ID_EV3_VERDE, 1, 0, 0]
            img.draw_detection(maior_blob)

        # 2. --- VARREDURA DO FOMO PARA AS ESFERAS ---
        for i, detection_list in enumerate(model.predict([img])):
            if i == 0:
                continue
            if len(detection_list) == 0:
                continue

            print("********** %s **********" % labels[i])
            for (x, y, w, h), score in detection_list:
                center_x = math.floor(x + (w / 2))
                center_y = math.floor(y + (h / 2))
                print(f"x {center_x}\ty {center_y}\tscore {score}")
                img.draw_circle((center_x, center_y, 12), color=colors[i])

                nome_classe = labels[i].lower()

                if "prata" in nome_classe:
                    objeto_esfera_prata = [center_x, center_y, distancia_real_mm, h, ID_EV3_PRATA, 1, 0, 0]
                elif "preta" in nome_classe:
                    objeto_esfera_preta = [center_x, center_y, distancia_real_mm, h, ID_EV3_PRETA, 1, 0, 0]

        # 3. --- HIERARQUIA DE PRIORIDADE RIGOROSA (PRATA > PRETA > PAREDES/TRIANGULOS) ---
        if objeto_esfera_prata is not None:
            objeto_final_para_ev3 = objeto_esfera_prata
        elif objeto_esfera_preta is not None:
            objeto_final_para_ev3 = objeto_esfera_preta
        elif objeto_parede is not None:
            objeto_final_para_ev3 = objeto_parede
        else:
            objeto_final_para_ev3 = None

        # ==========================================================================
        # 4. TRATAMENTO DO PAYLOAD E TRANSMISSÃO VIA LPF2 PARA O LEGO EV3
        # ==========================================================================
        if objeto_final_para_ev3 is not None:
            DataToSend = objeto_final_para_ev3
        else:
            DataToSend = [0, 0, distancia_real_mm, 0, 0, 7, 0, 0]

        mode = lpf2.current_mode
        if mode == 0:
            lpf2.load_payload('Int16', DataToSend)

        try:
            print("EV3 -> Data:", DataToSend, "FPS:", clock.fps())
        except OSError:
            pass

        gc.collect()
        utime.sleep_ms(1)
