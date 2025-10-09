# Project API Reference

<!-- v1 -->

This is the API documentation of the main folder

- [Project API Reference](#project-api-reference)
  - [Overview](#overview)
    - [C](#c)
      - [OpenCV2](#opencv2)
    - [D](#d)
      - [Download image](#download-image)
    - [J](#j)
      - [Javascript Object Notation](#javascript-object-notation)
    - [L](#l)
      - [leftMotorBackward](#leftmotorbackward)
      - [leftMotorForward](#leftmotorforward)
      - [leftMotorStop](#leftmotorstop)
      - [loop](#loop)
    - [M](#m)
      - [moveBackward](#movebackward)
      - [moveForward](#moveforward)
    - [N](#n)
      - [NumPy](#numpy)
    - [P](#p)
      - [printHelp](#printhelp)
      - [Detector](#detector)
    - [R](#r)
      - [Request](#request)
      - [rightMotorBackward](#rightmotorbackward)
      - [rightMotorForward](#rightmotorforward)
      - [rightMotorStop](#rightmotorstop)
    - [S](#s)
      - [setSpeed](#setspeed)
      - [setup](#setup)
      - [setupPins](#setuppins)
      - [stopCar](#stopcar)
      - [System](#system)
    - [T](#t)
      - [Traceback](#traceback)
      - [turnLeft](#turnleft)
      - [turnRight](#turnright)
  - [From Folders](#from-folders)
  - [Property](#property)
  - [Examples](#examples)
  - [Setup](#setup-1)
  - [Other sites](#other-sites)

---

## Overview

The following is the list of functions arranged in alphabetical order:

<!-- 
#### 
```  ```
> Definition at [Line , ./]()\
This \
By \:
1.
> The following table is about the function's private variables:

| No. | Variable name | Type | Usage | Notes |
| --- | ------------- | ---- | ------------------------- | ----- |
| 1. |  |  |  |  |

 -->

### C

#### OpenCV2
``` cv2 ```
> Definition at the Python3 environment of ``` cv2.py ```
This is an installed Python library for computer vision-related works.


### D

#### Download image
``` download_image(url --> rstring, timeout = 10 --> int) ```
> Definition at [Line 19-24, ./opencv读取网页判断tag.py](opencv读取网页判断tag.py)\
By assigning and processing the datas of the uploaded image from the given url as follows:
1. Assign ``` resp ```variable the metadata of the url
2. Raise the status of ``` resp ```variable
3. Assign ``` data ```variable 


### J

#### Javascript Object Notation
``` json ```
> Definition at the Python3 environment of ``` json.py ```
This is an installed Python library for scraping ``` .json ```files.


### L

#### leftMotorBackward
``` leftMotorBackward() ```
> Definition at [Line 65-68, ./movement.cpp](movement.cpp#L65-L68)\
This rotates the left motor backward by the following way:
1. Control low voltage in ``` IN1_PIN ```pin
2. Control high voltage in ``` IN2_PIN ```pin
>

#### leftMotorForward
``` leftMotorForward() ```
> Definition at [Line 59-62, ./movement.cpp](movement.cpp#L59-L62)\
This rotates the left motor foward by the following way:
1. Control high voltage in ``` IN1_PIN ```pin
2. Control low voltage in ``` IN2_PIN ```pin
>

#### leftMotorStop
``` leftMotorStop() ```
> Definition at [Line 71-74, ./movement.cpp](movement.cpp#L71-L74)\
This force the left motor to stop by the following way:
1. Control low voltage in ``` IN1_PIN ```pin
2. Control low voltage in ``` IN2_PIN ```pin
>

#### loop
``` loop() ```
> Definition at [Line 158-203, ./movement.cpp](movement.cpp#L158-L203)\
This controls the speed and movement of the car\


### M

#### moveBackward
``` moveBackward(speed = DEFAULT_SPEED --> int) ```
> Definition at [Line 111-115, ./movement.cpp](movement.cpp#L111-L115)\
This sends a command to the robot to move backward\
By gicing commands of both motors to move backward respectively (give voltage to the motors), than set the crusing speed.\
> The following table is about the function's private variables:

| No. | Variable name | Type | Usage | Notes |
| --- | ------------- | ---- | ------------------------- | ----- |
| 1. | DEFAULT speed | [int]() | the default speed of robot | Constant |
| 2. | speed | [int]() | the set speed of the robot | int range |

#### moveForward
``` moveForward(speed = DEFAULT_SPEED --> int) ```
> Definition at [Line 103-108, ./movement.cpp](movement.cpp#L103-L108)\
This sends a command to the robot to move forward\
By giving commands of both motors to move forward respectively (give voltage to the motors), than set the cruising speed.\
The following table is about the function's private variables:

| No. | Variable name | Type | Usage | Notes |
| --- | ------------- | ---- | ------------------------- | ----- |
| 1. | DEFAULT speed | [int]() | the default speed of robot | Constant |
| 2. | speed | [int]() | the set speed of the robot | int range |


### N

#### NumPy
``` np ```
> Definition at the Python3 environment of ``` numpy.py ```
This is an installed Python library for large-body high-level logic calculation and extended math.


### P

#### printHelp
``` printHelp() ```
> Definition at [Line 140-148, ./movement.cpp](movement.cpp#L140-L148)\
This prints the help menu\


#### Detector
``` pupil_apriltags.Detector ```
> Definition at the Python3 environment of ``` pupil_apriltags.py ```
This is an installed Python library for detecting April tags.

### R

#### Request
``` requests ```
> Definition at the Python3 environment of ``` request.py ```
This is an installed Python library for visiting websites and access metadata.

#### rightMotorBackward
``` rightMotorBackward() ```
> Definition at [Line 83-86, ./movement.cpp](movement.cpp#L83-L86)\
This rotates the right motor backward by the following way:
1. Control low voltage in ``` IN3_PIN ```pin
2. Control high voltage in ``` IN4_PIN ```pin
>

#### rightMotorForward
``` rightMotorForward() ```
> Definition at [Line 77-80, ./movement.cpp](movement.cpp#L77-80)\
This rotates the right motor foward by the following way:
1. Control high voltage in ``` IN3_PIN ```pin
2. Control low voltage in ``` IN4_PIN ```pin
>

#### rightMotorStop
``` rightMotorStop() ```
> Definition at [Line 89-92, ./movement.cpp](movement.cpp#L89-L92)\
This force the right motor to stop by the following way:
1. Control low voltage in ``` IN3_PIN ```pin
2. Control low voltage in ``` IN4_PIN ```pin
>


### S

#### setSpeed
``` setSpeed(leftSpeed --> int, rightspeed --> int) ```
> Definition at [Line 95-100, ./movement.cpp](movement.cpp#L95-L100)\
This set the speed of the robot\
By setting writing the speed value for each motors to the PWM channels respectively\
Please note that the program will first write value to PWM channel``` PWM_CHANNEL_A ```, than to ``` PWM_CHANNEL_B ```.  Whereas ``` PWM_CHANNEL_A ``` is responsible for left motor and ``` PWM_CHANNEL_B``` is responsible for right motor.\
The following table is about the function's private variables:

| No. | Variable name | Type | Usage | Notes |
| --- | ------------- | ---- | ------------------------- | ----- |
| 1. | leftSpeed | int | Speed set for left motor | range from 0-255 |
| 2. | rightSpeed | int | Speed set for right motor | range from 0-255|

#### setup
``` setup() ```
> Definition at [Line 150-156, ./movement.cpp](movement.cpp#L150-L156)\
This setup all the functions of the robot\
The following response is according to Microsoft Bing Copilot using GPT-5\:
```
Great question—let’s break this down step by step. This is an **Arduino-style `setup()` function**, which runs **once** when the ESP32-CAM board powers up or resets. Here’s what each line does:

---

### 🔎 Line-by-line explanation

1. **`Serial.begin(115200);`**
   - Initializes the serial communication between the ESP32-CAM and your computer (via USB or UART).
   - The number `115200` is the **baud rate** (bits per second). It must match the setting in your Serial Monitor to see readable output.

2. **`delay(1000);`**
   - Pauses the program for **1000 milliseconds (1 second)**.
   - This short delay ensures the serial connection has time to stabilize before sending data.

3. **`Serial.println("ESP32-CAM 两轮小车示例启动");`**
   - Prints a message to the Serial Monitor:  
     **"ESP32-CAM 两轮小车示例启动"** → which means *"ESP32-CAM two-wheel car example started"* in Chinese.
   - This acts as a startup banner so you know the program has begun running.

4. **`setupPins();`**
   - Calls a custom function (defined elsewhere in your code).
   - Typically, this function configures the **GPIO pins** of the ESP32-CAM (e.g., setting motor driver pins as outputs, configuring sensors, etc.).

5. **`printHelp();`**
   - Calls another custom function.
   - Likely prints instructions or a command list to the Serial Monitor, so you know how to control the two-wheel car (e.g., forward, backward, stop commands).

---

### 🧩 Putting it all together
When the ESP32-CAM starts:
- It opens a serial connection for debugging/interaction.
- Waits a moment to stabilize.
- Prints a startup message.
- Configures hardware pins for the car.
- Displays a help menu with available commands.

In short: **this `setup()` function initializes communication, prepares the hardware, and gives the user guidance on how to interact with the ESP32-CAM two-wheel car project.**
```

#### setupPins
``` setupPins() ```
> Definition at [Line 33-54, ./movement.cpp](movement.cpp#L33-L54)\
This initializes the pins\
The following response is according to GitHub Copilot using GPT-5 mini\: 

```

Here's what that function does, step by step (the inline comment is Chinese: "Pin initialization"):

- Sets the four direction pins (IN1_PIN, IN2_PIN, IN3_PIN, IN4_PIN) as outputs using pinMode. These are typically the H-bridge direction control pins for two DC motors.
- Configures two PWM channels using ESP32's ledc API:
  - ledcSetup(PWM_CHANNEL_A, PWM_FREQ, PWM_RESOLUTION) sets up channel A with the given frequency and resolution (bits).
  - ledcAttachPin(ENA_PIN, PWM_CHANNEL_A) attaches the ENA_PIN (motor enable / PWM input) to channel A.
  - The same is done for channel B and ENB_PIN.
  (Note: ledcSetup/ledcAttachPin are ESP32-specific functions for hardware PWM.)
- Stops the motors initially:
  - Sets all direction pins LOW with digitalWrite, so no direction outputs are asserted.
  - Writes duty 0 to both PWM channels with ledcWrite(PWM_CHANNEL_A, 0) and ledcWrite(PWM_CHANNEL_B, 0), which sets PWM duty to zero (motor off).

Additional details:
- PWM_RESOLUTION is the number of bits of duty resolution; the duty value range is 0..(2^PWM_RESOLUTION - 1).
- PWM_FREQ is the PWM frequency in Hz.
- This function ensures the motor driver pins are configured and motors are in a safe, stopped state at startup.

```

#### stopCar
``` stopCar() ```
> Definition at [Line 132-137, ./movement.cpp](movement.cpp#L132-L137)
This sends a command to the robot to stop.\
By giving commands to set the motor speed to ``` 0 ``` than forcing both motors to stop.

#### System
``` sys ```
> Definition at the Python3 environment of ``` sys.py ```
This is an installed Python library for Python-system connection.


### T

#### Traceback
``` traceback ```
> Definition at the Python of ``` traceback.py ```
This is a Python library for ERROR outputs.

#### turnLeft
``` turnLeft(speed = DEFAULT_SPEED --> int) ```
> Definition at [Line 118-122, ./movement.cpp](movement.cpp#L118-L122)\
This sends a command to the robot to turn left.\
By giving commands of left motor backward and right motor foward (give voltage to the motors), than set the cruising speed.\
The following table is about the function's private variables:

| No. | Variable name | Type | Usage | Notes |
| --- | ------------- | ---- | ------------------------- | ----- |
| 1. | DEFAULT speed | [int]() | the default speed of robot | Constant |
| 2. | speed | [int]() | the set speed of the robot | int range |

#### turnRight
``` turnRight(speed = DEFAULT_SPEED --> int) ```
> Definition at [Line 125-129, ./movement.cpp](movement.cpp#L125-L129)\
This sends a command to the robot to turn right.\
By giving commands of left motor foward and right motor backward (give voltage to the motors), than set the cruising speed.\
The following table is about the function's private variables:

| No. | Variable name | Type | Usage | Notes |
| --- | ------------- | ---- | ------------------------- | ----- |
| 1. | DEFAULT speed | [int]() | the default speed of robot | Constant |
| 2. | speed | [int]() | the set speed of the robot | int range |


---

## From Folders

The following is the list of functions by it's PATH

<!-- 
| ```  ``` |
| --- |
| This  |
| [Goto reference]() |
 -->

[./](/)\
&ensp;This is the root directory\
&emsp;[./Main](/Main/)\
&emsp;&ensp;This is the main project folder\
&emsp;&emsp;[./Main/CityU_2025URfallTraining.code-workspace](/Main/CityU_2025URfallTraining.code-workspace)\
&emsp;&emsp;&ensp;This is the Visual Studio Code workspace metadata\
&emsp;&emsp;[./Main/codex.py](/Main/codex.py)\
&emsp;&emsp;&ensp;This is the file integrating codes\
&emsp;&emsp;[./Main/cpptools-macOS-arm64.vsix](/Main/cpptools-macOS-arm64.vsix)\
&emsp;&emsp;&ensp;This is the Visual Studio Code extention installer for C/C++
&emsp;&emsp;[./Main/GitHub.copilot-1.257.1316.vsix](/Main/GitHub.copilot-1.257.1316.vsix)\
&emsp;&emsp;&ensp;This is the Visual Studio Code extention installer for GitHub Copilot\
&emsp;&emsp;[./Main/GitHub.copilot-chat-0.23.2024120501.vsix](/Main/GitHub.copilot-chat-0.23.2024120501.vsix)\
&emsp;&emsp;&ensp;This is the Visual Studio Code extention installer for GitHub Copilot Chat\
&emsp;&emsp;[./Main/lib.py](/Main/lib.py)\
&emsp;&emsp;&ensp;This is the main python library\
&emsp;&emsp;[./Main/main.py](/Main/main.py)\
&emsp;&emsp;&ensp;This is the main python file\
&emsp;[./APIreference.md](/APIreference.md)\
&emsp;&ensp;This is the Markdown file for API documentation\
&emsp;[./movement.cpp](/movement.cpp)\
&emsp;&ensp;This is the C++ file for controlling the robot's movement\

| ``` setupPins() ``` |
| ------------------- |
|This initializes the pins for the robot|
|[Goto refrence](#setuppins) |

| ``` leftMotorForward() ``` |
| -------------------------- |
| This rotates the left motor clockwise |
| [Goto refrence](#leftmotorforward) |

| ``` leftMotorBackward() ``` |
| --------------------------- |
| This rotates the left motor anticlockwise |
| [Goto refrence](#leftmotorbackward) |

| ``` leftMotorStop() ``` |
| ----------------------- |
| This stops the left motor |
| [Goto refrence](#leftmotorstop) |

| ``` rightMotorForward() ``` |
| --------------------------- |
| This rotates the right motor clockwise |
| [Goto reference](#rightmotorforward) |

| ``` rightMotorBackward() ``` |
| ---------------------------- |
| This rotates the right motor anticlockwise |
| [Goto reference](#rightmotorbackward) |

| ``` rightMotorStop() ``` |
| ------------------------ |
| This stops the right motor |
| [Goto reference](#rightmotorstop) |

| ``` setSpeed() ``` |
| ------------------ |
| This set the vehicle speed |
| [Goto reference](#setspeed) |

| ``` moveForward(int speed = DEFAULT_SPEED) ``` |
| ---------------------------------------------- |
| This makes the vehicle move foward |
| [Goto reference](#moveforward) |

| ``` moveBackward(int speed = DEFAULT_SPEED) ``` |
| ----------------------------------------------- |
| This makes the vehicle move backward |
| [Goto reference](#movebackward) |

| ``` turnLeft(int speed = DEFAULT_SPEED) ``` |
| ------------------------------------------- |
| This makes the vehicle turn left |
| [Goto reference](#turnleft) |

| ``` turnRight(int speed = DEFAULT_SPEED) ``` |
| -------------------------------------------- |
| This makes the vehicle turn right |
| [Goto reference](#turnright) |

| ``` stopCar() ``` |
| ----------------- |
| This stops the car |
| [Goto reference](#stopcar) |

| ``` printHelp() ``` |
| ------------------- |
| This prints the help menu |
| [Goto reference](#printhelp) |

| ``` setup() ``` |
| --------------- |
| This initializes the vehicle |
| [Goto reference](#setup) |

| ``` loop() ``` |
| -------------- |
| This is the control system of the vehicle |
| [Goto reference](#loop) |

&emsp;[./opencv读取网页判断tag.py](/opencv读取网页判断tag.py)\
&emsp;&ensp;This is the Python file for localhost to detect AprilTag\
&emsp;[./Workshop_demo_cam.cpp](/Workshop_demo_cam.cpp)\
&emsp;&ensp;This is the C++ demo file for robot calling the camera. \


---

## Property

This is the definitiion of each public variables of each files


---

## Examples


---

## Setup

## Other sites
