/* Includes ---------------------------------------------------------------- */
#include <Arduino.h>
#include <Wire.h>               // Biblioteca estável do Arduino
#include <S3_inferencing.h>     // Header gerado pelo Edge Impulse
#include "edge-impulse-sdk/dsp/image/image.hpp"
#include "esp_camera.h"

// --- PINAGEM INTEGRAL E OFICIAL DA FREENOVE ESP32-S3 ---
#define PWDN_GPIO_NUM     -1
#define RESET_GPIO_NUM    -1
#define XCLK_GPIO_NUM     15
#define SIOD_GPIO_NUM      4  // SCCB SDA da Câmera
#define SIOC_GPIO_NUM      5  // SCCB SCL da Câmera
#define Y9_GPIO_NUM       16
#define Y8_GPIO_NUM       17
#define Y7_GPIO_NUM       18
#define Y6_GPIO_NUM       12
#define Y5_GPIO_NUM       10
#define Y4_GPIO_NUM        8
#define Y3_GPIO_NUM        9
#define Y2_GPIO_NUM       11
#define VSYNC_GPIO_NUM     6
#define HREF_GPIO_NUM      7
#define PCLK_GPIO_NUM     13

// --- CONFIGURAÇÃO I2C SLAVE DO EV3 ---
#define PINO_SDA_EV3       1
#define PINO_SCL_EV3       2
#define SLAVE_ADDRESS   0x04

/* Constant defines -------------------------------------------------------- */
#define EI_CAMERA_RAW_FRAME_BUFFER_COLS           320
#define EI_CAMERA_RAW_FRAME_BUFFER_ROWS           240
#define EI_CAMERA_FRAME_BYTE_SIZE                 3
#define THRESHOLD_FOMO                            0.55f 

/* Private variables ------------------------------------------------------- */
static bool debug_nn = false; 
static bool is_initialised = false;
uint8_t *snapshot_buf; 

// Variáveis voláteis atualizadas pela IA no Core 1 e lidas pelo I2C no Core 0
volatile uint8_t ev3_bola_id = 0;
volatile uint8_t ev3_centro_x = 0;
volatile uint8_t ev3_centro_y = 0;
volatile uint8_t ev3_confianca = 0;

uint8_t dados_envio[8] = {0}; // Buffer de 8 bytes requisitado pelo EV3

static camera_config_t camera_config = {
    .pin_pwdn = PWDN_GPIO_NUM,
    .pin_reset = RESET_GPIO_NUM,
    .pin_xclk = XCLK_GPIO_NUM,
    .pin_sscb_sda = SIOD_GPIO_NUM,
    .pin_sscb_scl = SIOC_GPIO_NUM,

    .pin_d7 = Y9_GPIO_NUM,
    .pin_d6 = Y8_GPIO_NUM,
    .pin_d5 = Y7_GPIO_NUM,
    .pin_d4 = Y6_GPIO_NUM,
    .pin_d3 = Y5_GPIO_NUM,
    .pin_d2 = Y4_GPIO_NUM,
    .pin_d1 = Y3_GPIO_NUM,
    .pin_d0 = Y2_GPIO_NUM,
    .pin_vsync = VSYNC_GPIO_NUM,
    .pin_href = HREF_GPIO_NUM,
    .pin_pclk = PCLK_GPIO_NUM,

    .xclk_freq_hz = 20000000,
    .ledc_timer = LEDC_TIMER_0,
    .ledc_channel = LEDC_CHANNEL_0,

    .pixel_format = PIXFORMAT_JPEG, 
    .frame_size = FRAMESIZE_QVGA,    
    .jpeg_quality = 12, 
    .fb_count = 1,       
    .fb_location = CAMERA_FB_IN_PSRAM,
    .grab_mode = CAMERA_GRAB_WHEN_EMPTY,
    
    .sccb_i2c_port = 0 
};

/* Function declarations ---------------------------------------------------- */
bool ei_camera_init(void);
void ei_camera_deinit(void);
bool ei_camera_capture(uint32_t img_width, uint32_t img_height, uint8_t *out_buf);
static int ei_camera_get_data(size_t offset, size_t length, float *out_ptr);

TaskHandle_t TarefaI2C_EV3;

// --- FUNÇÕES DE COMUNICAÇÃO I2C DO EV3 ---
void receiveData(int byteCount) {
    while (Wire1.available() > 0) {
        int val = Wire1.read();
        Serial.print("EV3 pediu registro/dado: ");
        Serial.println(val);
    }
}

void sendData() {
    // --- ORGANIZAÇÃO CORRIGIDA COM BASE NO SEU RETORNO REAL ---
    
    dados_envio[0] = ev3_centro_y;  // cai no BYTE 3 do EV3
    dados_envio[1] = ev3_bola_id;   // cai no BYTE 1 do EV3 <- ID CONFIGURADO AQUI!
    dados_envio[2] = ev3_centro_x;  // cai no BYTE 2 do EV3
    dados_envio[3] = ev3_confianca; // cai no BYTE 4 do EV3
    
    // Bytes restantes limpos/zerados (Correspondem aos Bytes 5, 6, 7 e 8 do EV3)
    dados_envio[4] = 0;             
    dados_envio[5] = 0;             
    dados_envio[6] = 0;             
    dados_envio[7] = 0;             

    Wire1.write(dados_envio, 8);
}

// --- TAREFA DO CORE 0: INICIALIZA E GERENCIA O SLAVE DO EV3 ---
void LoopI2C_Core0(void * pvParameters) {
    Serial.println("Core 0: A iniciar Wire1 para o EV3...");
    
    Wire1.begin((uint8_t)SLAVE_ADDRESS, PINO_SDA_EV3, PINO_SCL_EV3, 100000);
    Wire1.onReceive(receiveData);
    Wire1.onRequest(sendData);
    
    Serial.println("Core 0: Wire1 configurado com sucesso e sem erros!");
    
    for(;;) {
        vTaskDelay(pdMS_TO_TICKS(1000)); 
    }
}

void setup() {
    delay(3000); 
    Serial.begin(115200);
    while (!Serial);
    
    Serial.println("A iniciar o sistema integrado estável FOMO (OV5640) + MultiCore I2C EV3...");
    
    // 1. Inicializa a Câmera primeiro no Core 1
    if (ei_camera_init() == false) {
        Serial.println("Falha ao inicializar a Câmara OV5640!");
    } else {
        Serial.println("Câmara OV5640 inicializada com sucesso!");
    }

    delay(500); 

    // 2. Cria a tarefa do EV3 fixada no CORE 0 após a câmera já estar ativa
    xTaskCreatePinnedToCore(
        LoopI2C_Core0,        
        "TarefaI2C_EV3",      
        4096,                 
        NULL,                 
        3,                    
        &TarefaI2C_EV3,       
        0                     
    );

    Serial.println("\nA iniciar inferência contínua em 2 segundos...");
    delay(2000);
}

void loop() {
    if (ei_sleep(5) != EI_IMPULSE_OK) {
        return;
    }

    snapshot_buf = (uint8_t*)malloc(EI_CAMERA_RAW_FRAME_BUFFER_COLS * EI_CAMERA_RAW_FRAME_BUFFER_ROWS * EI_CAMERA_FRAME_BYTE_SIZE);

    if (snapshot_buf == nullptr) {
        Serial.println("ERR: Falha ao alocar o buffer de snapshot!");
        return;
    }

    ei::signal_t signal;
    signal.total_length = EI_CLASSIFIER_INPUT_WIDTH * EI_CLASSIFIER_INPUT_HEIGHT;
    signal.get_data = &ei_camera_get_data;

    if (ei_camera_capture((size_t)EI_CLASSIFIER_INPUT_WIDTH, (size_t)EI_CLASSIFIER_INPUT_HEIGHT, snapshot_buf) == false) {
        Serial.println("Falha ao capturar a imagem");
        free(snapshot_buf);
        return;
    }

    ei_impulse_result_t result = { 0 };

    EI_IMPULSE_ERROR err = run_classifier(&signal, &result, debug_nn);
    if (err != EI_IMPULSE_OK) {
        Serial.printf("ERR: Falha ao executar o classificador (%d)\n", err);
        free(snapshot_buf);
        return;
    }

#if EI_CLASSIFIER_OBJECT_DETECTION == 1
    bool alvo_encontrado = false;

    for (uint32_t i = 0; i < result.bounding_boxes_count; i++) {
        ei_impulse_result_bounding_box_t bb = result.bounding_boxes[i];
        
        if (bb.value >= THRESHOLD_FOMO) {
            alvo_encontrado = true;
            int bola_id = 0;
            
            if (strcmp(bb.label, "prata") == 0) {
                bola_id = 1;
            } else if (strcmp(bb.label, "preta") == 0) {
                bola_id = 2;
            }

            int centro_x = bb.x + (bb.width / 2);
            int centro_y = bb.y + (bb.height / 2);

            // Atualiza as coordenadas em tempo real com proteção de interrupção
            noInterrupts();
            ev3_bola_id = (uint8_t)bola_id;
            ev3_centro_x = (uint8_t)centro_x;
            ev3_centro_y = (uint8_t)centro_y;
            ev3_confianca = (uint8_t)(bb.value * 100);
            interrupts();

            Serial.printf("DATA:%d,%d,%d,%.2f\n", bola_id, centro_x, centro_y, bb.value);
            break; 
        }
    }

    if (!alvo_encontrado) {
        noInterrupts();
        ev3_bola_id = 0;
        ev3_centro_x = 0;
        ev3_centro_y = 0;
        ev3_confianca = 0;
        interrupts();
        Serial.println("DATA:0,0,0,0.00");
    }
#endif

    free(snapshot_buf);
}

// --- FUNÇÕES COMPLEMENTARES DA CÂMERA ---
bool ei_camera_init(void) {
    if (is_initialised) return true;
    esp_err_t err = esp_camera_init(&camera_config);
    if (err != ESP_OK) {
        Serial.printf("Camera init failed with error 0x%x\n", err);
        return false;
    }
    is_initialised = true;
    return true;
}

void ei_camera_deinit(void) {
    esp_err_t err = esp_camera_deinit();
    if (err != ESP_OK) {
        Serial.println("Camera deinit failed");
        return;
    }
    is_initialised = false;
}

bool ei_camera_capture(uint32_t img_width, uint32_t img_height, uint8_t *out_buf) {
    if (!is_initialised) {
        Serial.println("ERR: Câmara não inicializada");
        return false;
    }
    camera_fb_t *fb = esp_camera_fb_get();
    if (!fb) {
        Serial.println("Camera capture failed");
        return false;
    }
    bool converted = fmt2rgb888(fb->buf, fb->len, PIXFORMAT_JPEG, snapshot_buf);
    esp_camera_fb_return(fb);
    if (!converted) {
        Serial.println("Conversão para RGB888 falhou");
        return false;
    }
    if ((img_width != EI_CAMERA_RAW_FRAME_BUFFER_COLS) || (img_height != EI_CAMERA_RAW_FRAME_BUFFER_ROWS)) {
        ei::image::processing::crop_and_interpolate_rgb888(
            out_buf,
            EI_CAMERA_RAW_FRAME_BUFFER_COLS,
            EI_CAMERA_RAW_FRAME_BUFFER_ROWS,
            out_buf,
            img_width,
            img_height
        );
    }
    return true;
}

static int ei_camera_get_data(size_t offset, size_t length, float *out_ptr) {
    size_t pixel_ix = offset * 3;
    size_t pixels_left = length;
    size_t out_ptr_ix = 0;
    
    while (pixels_left != 0) {
        out_ptr[out_ptr_ix] = (snapshot_buf[pixel_ix + 2] << 16) + 
                              (snapshot_buf[pixel_ix + 1] << 8) + 
                               snapshot_buf[pixel_ix];
        out_ptr_ix++;
        pixel_ix += 3;
        pixels_left--;
    }
    return 0;
}
