import serial
import time

# !!! Defina aqui a mesma porta COM que aparece no seu VS Code !!!
porta_com = 'COM19' 
baud_rate = 115200

print(f"Conectando na porta {porta_com}...")
try:
    ser = serial.Serial(porta_com, baud_rate, timeout=2)
    time.sleep(2)
    print("Conectado! Aguardando fotos da ESP32-S3...")
    ser.reset_input_buffer() 
except Exception as e:
    print(f"Erro ao conectar: {e}")
    exit()

buffer_serial = bytearray()

while True:
    try:
        if ser.in_waiting > 0:
            dados_lidos = ser.read(ser.in_waiting)
            buffer_serial.extend(dados_lidos)
        else:
            time.sleep(0.01)
            continue

        marcador_inicio = b"START_OF_IMAGE"
        marcador_fim = b"END_OF_IMAGE"

        if marcador_inicio in buffer_serial and marcador_fim in buffer_serial:
            idx_inicio = buffer_serial.find(marcador_inicio) + len(marcador_inicio)
            idx_fim = buffer_serial.find(marcador_fim)
            
            if idx_fim > idx_inicio:
                print("Recebendo nova imagem e salvando...")
                dados_imagem = buffer_serial[idx_inicio:idx_fim]
                
                # Garante a remoção de quebras de linha acidentais
                dados_imagem = dados_imagem.strip(b"\r\n ")
                
                nome_arquivo = f"foto_esp32_{int(time.time())}.jpg"
                with open(nome_arquivo, "wb") as f:
                    f.write(dados_imagem)
                    
                print(f"[SUCESSO] Foto salva na pasta como: {nome_arquivo}")
                buffer_serial = buffer_serial[idx_fim + len(marcador_fim):]
            else:
                buffer_serial = buffer_serial[idx_inicio - len(marcador_inicio):]

    except KeyboardInterrupt:
        print("\nPrograma encerrado pelo usuário.")
        ser.close()
        break
    except Exception as e:
        print(f"Erro no loop: {e}")
        break
