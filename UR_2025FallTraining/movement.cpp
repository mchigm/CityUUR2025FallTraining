/*
  ESP32-CAM 两轮小车差分驱动示例（PlatformIO + Arduino 框架）
  - 请在顶部根据你的板子/电路调整引脚定义（注意摄像头可能占用很多 GPIO）
  - 使用一个常见的电机驱动（例如 L298N / TB6612 / C610 等）
  - 接线原则：ENx 接 PWM，INx 接方向控制（高/低）
  - 提供 moveForward / moveBackward / turnLeft / turnRight / stopFive functions
  - 串口交互用于单步测试: 输入 f/b/l/r/s 对应前后左转右停
*/

#include <Arduino.h>

#include <pybind11/pybind11.h> // Import pybind11 library for python connection
namespace py = pybind11; // actvate a place for pybind

// ======= 根据实际电路修改这里的引脚 =======
// 下面是示例引脚，可能与摄像头冲突。上传前请务必确认这些 GPIO 对你的 ESP32-CAM 是可用的。
// 如果冲突，替换为你确认空闲的 GPIO。
const int ENA_PIN = 14;   // Motor A PWM (左电机 PWM / ENA)
const int IN1_PIN = 12;   // Motor A DIR pin 1
const int IN2_PIN = 13;   // Motor A DIR pin 2

const int ENB_PIN = 27;   // Motor B PWM (右电机 PWM / ENB)
const int IN3_PIN = 26;   // Motor B DIR pin 1
const int IN4_PIN = 25;   // Motor B DIR pin 2

// PWM 设置（ESP32 使用 ledc）
const int PWM_FREQ = 1000;    // PWM 频率 (Hz)
const int PWM_RESOLUTION = 8; // 分辨率 (bit) -> 0-255
const int PWM_CHANNEL_A = 0;  // ledc channel for ENA
const int PWM_CHANNEL_B = 1;  // ledc channel for ENB

// 默认速度（0 - 255）
const int DEFAULT_SPEED = 200;

// ======= 引脚初始化 =======
void setupPins() {
  // 方向引脚
  pinMode(IN1_PIN, OUTPUT);
  pinMode(IN2_PIN, OUTPUT);
  pinMode(IN3_PIN, OUTPUT);
  pinMode(IN4_PIN, OUTPUT);

  // PWM 引脚：使用 ledc 设置
  ledcSetup(PWM_CHANNEL_A, PWM_FREQ, PWM_RESOLUTION);
  ledcAttachPin(ENA_PIN, PWM_CHANNEL_A);

  ledcSetup(PWM_CHANNEL_B, PWM_FREQ, PWM_RESOLUTION);
  ledcAttachPin(ENB_PIN, PWM_CHANNEL_B);

  // 初始停止
  digitalWrite(IN1_PIN, LOW);
  digitalWrite(IN2_PIN, LOW);
  digitalWrite(IN3_PIN, LOW);
  digitalWrite(IN4_PIN, LOW);
  ledcWrite(PWM_CHANNEL_A, 0);
  ledcWrite(PWM_CHANNEL_B, 0);
}

// ======= 运动控制函数（对称：左电机 = A，右电机 = B） =======

// 设置左电机向前（A：IN1 HIGH, IN2 LOW）
void leftMotorForward() {
  digitalWrite(IN1_PIN, HIGH);
  digitalWrite(IN2_PIN, LOW);
}

// 设置左电机向后
void leftMotorBackward() {
  digitalWrite(IN1_PIN, LOW);
  digitalWrite(IN2_PIN, HIGH);
}

// 停止左电机（两引脚都 LOW）
void leftMotorStop() {
  digitalWrite(IN1_PIN, LOW);
  digitalWrite(IN2_PIN, LOW);
}

// 设置右电机向前（B：IN3 HIGH, IN4 LOW）
void rightMotorForward() {
  digitalWrite(IN3_PIN, HIGH);
  digitalWrite(IN4_PIN, LOW);
}

// 设置右电机向后
void rightMotorBackward() {
  digitalWrite(IN3_PIN, LOW);
  digitalWrite(IN4_PIN, HIGH);
}

// 停止右电机
void rightMotorStop() {
  digitalWrite(IN3_PIN, LOW);
  digitalWrite(IN4_PIN, LOW);
}

// 将速度写入 PWM（0-255）
void setSpeed(int leftSpeed, int rightSpeed) {
  leftSpeed = constrain(leftSpeed, 0, 255);
  rightSpeed = constrain(rightSpeed, 0, 255);
  ledcWrite(PWM_CHANNEL_A, leftSpeed);
  ledcWrite(PWM_CHANNEL_B, rightSpeed);
}

// 前进：两电机正向，速度可调
void moveForward(int speed = DEFAULT_SPEED) {
  // 左右都正向
  leftMotorForward();
  rightMotorForward();
  setSpeed(speed, speed);
}

// 后退：两电机反向
void moveBackward(int speed = DEFAULT_SPEED) {
  leftMotorBackward();
  rightMotorBackward();
  setSpeed(speed, speed);
}

// 就地左转（原地旋转）：左反、右正
void turnLeft(int speed = DEFAULT_SPEED) {
  leftMotorBackward();
  rightMotorForward();
  setSpeed(speed, speed);
}

// 就地右转（原地旋转）：左正、右反
void turnRight(int speed = DEFAULT_SPEED) {
  leftMotorForward();
  rightMotorBackward();
  setSpeed(speed, speed);
}

// 巡航停止（刹车到停止）：两侧停止 pwm 为 0
void stopCar() {
  setSpeed(0, 0);
  // 可选择将方向引脚设为 LOW（断开）
  leftMotorStop();
  rightMotorStop();
}

// ======= 测试交互：通过串口下发命令进行单步测试 =======
void printHelp() {
  Serial.println("控制命令 (发送单字符并回车):");
  Serial.println("  f  前进");
  Serial.println("  b  后退");
  Serial.println("  l  左转");
  Serial.println("  r  右转");
  Serial.println("  s  停止");
  Serial.println("  1-9 设置速度 (1->最慢, 9->最快)");
}

void setup() {
  Serial.begin(115200);
  delay(1000);
  Serial.println("ESP32-CAM 两轮小车示例启动");
  setupPins();
  printHelp();
}

void loop() {
  if (Serial.available()) {
    String cmd = Serial.readString( );
    cmd.trim();
    if (cmd.length() == 0) return;
    char c = cmd.charAt(0);

    // 速度按 1-9 选择
    if (c >= '1' && c <= '9') {
      int level = c - '1'; // 0..8
      int speed = map(level, 0, 8, 50, 255); // 映射到 50..255
      Serial.printf("设置速度为 %d\n", speed);
      // 仅设置 PWM，不改变方向
      ledcWrite(PWM_CHANNEL_A, speed);
      ledcWrite(PWM_CHANNEL_B, speed);
    }

    switch (c) {
      case 'f':
        Serial.println("前进");
        moveForward();
        break;
      case 'b':
        Serial.println("后退");
        moveBackward();
        break;
      case 'l':
        Serial.println("左转");
        turnLeft();
        break;
      case 'r':
        Serial.println("右转");
        turnRight();
        break;
      case 's':
        Serial.println("停止");
        stopCar();
        break;
      default:
        Serial.println("未知命令");
        printHelp();
        break;
    }
  }
  // 若需要可添加超时自动 stop 的逻辑
}