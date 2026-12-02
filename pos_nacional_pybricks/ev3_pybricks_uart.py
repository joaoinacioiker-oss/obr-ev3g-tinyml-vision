# LEGO Mindstorms EV3 (Firmware Pybricks 4.1.3) - Validação Pós-Nacional (Dez/2026)
# Autor: João Inácio Barros Ferreira (Equipe TECFLOR)
# Comunicação UART Direta (115200 bps) na Porta S2 + Controle Smoothstep para Esteiras

from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor
from pybricks.iodevices import UARTDevice
from pybricks.parameters import Port, Direction
from pybricks.tools import wait

ev3 = EV3Brick()
motor_esq = Motor(Port.B, Direction.CLOCKWISE)
motor_dir = Motor(Port.C, Direction.CLOCKWISE)

uart = UARTDevice(Port.S2, baudrate=115200)

# --- PARÂMETROS PARA ESTEIRAS ---
VEL_RETA = 220          # Velocidade base na reta
VEL_CURVA = 120         # Desacelera automaticamente na curva fechada
ERRO_RAMPA = 25.0
MULTIPLICADOR_GIRO = 5.5
VEL_GAP = 160


def mover_esteiras(vel_e, vel_d):
    motor_esq.run(vel_e)
    motor_dir.run(vel_d)


def parar_esteiras():
    motor_esq.brake()
    motor_dir.brake()


ev3.speaker.beep(800, 150)
print("RAYQUAZA pronto! Lendo OpenMV via UART direta (115200 bps)...")

buffer = ""
ultimo_id_printado = 1

while True:
    qtd = uart.waiting()
    if qtd > 0:
        try:
            buffer += str(uart.read(qtd), "utf-8")
        except Exception:
            buffer = ""

        if "\n" in buffer:
            linhas = buffer.split("\n")
            ultima_linha = linhas[-2].strip()
            buffer = linhas[-1]

            partes = ultima_linha.split(",")
            if len(partes) == 2:
                try:
                    id_visao = int(partes[0])
                    erro_angulo = int(partes[1])

                    if id_visao in (3, 4, 5):
                        parar_esteiras()
                        if id_visao == 3 and ultimo_id_printado != 3:
                            print(">>> VIU VERDE: ESQUERDA (PARADO) <<<")
                            ev3.speaker.beep(1000, 80)
                        elif id_visao == 4 and ultimo_id_printado != 4:
                            print(">>> VIU VERDE: DIREITA (PARADO) <<<")
                            ev3.speaker.beep(1200, 80)
                        elif id_visao == 5 and ultimo_id_printado != 5:
                            print(">>> VIU VERDE: 180 GRAUS / DUPLO (PARADO) <<<")
                            ev3.speaker.beep(1500, 120)

                    elif id_visao == 1:
                        # Rampa suave (Smoothstep): reduz velocidade base conforme a curva fecha
                        r = min(1.0, abs(erro_angulo) / ERRO_RAMPA)
                        r = r * r * (3.0 - 2.0 * r)
                        vel_base = VEL_RETA + (VEL_CURVA - VEL_RETA) * r

                        giro = erro_angulo * MULTIPLICADOR_GIRO
                        mover_esteiras(vel_base + giro, vel_base - giro)

                    elif id_visao == 0:
                        mover_esteiras(VEL_GAP, VEL_GAP)

                    ultimo_id_printado = id_visao

                except ValueError:
                    pass

    wait(2)
