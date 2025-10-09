```mermaid
[ Guide ]
┃
┃
┃
┣━━━┯ root((Structure))
┃   │
┃   │
┃   ├────── [Main -- Code execution](main.py)
┃   │
┃   ├────── [Library -- Gathering of all essential functions](lib.pyw)
┃   │
┃   ├────── [Function sets -- All worlflows](libs.py)
┃   │
┃   ├───┬── > Hardware
┃   │   │
┃   │   ├──── [General movement -- control toolbox](movement.pyx)
┃   │   │
┃   │   ├──── [Sensors](sensing.py)
┃   │   │
┃   │   ├──── [Actuators](robotics.py)
┃   │   │
┃   │   ├──── [Path planning](PS.pyw)
┃   │   │
┃   ├───┼─ > Software
┃   │   │
┃   │   ├──── [Utility functions -- calculation toolbox](functions.py)
┃   │   │
┃   │   ├──── [Computer Vision library -- CV toolbox](detection.py)
┃   │   │
┃   │   └──── [Augmented Computer Vision](CV.pyw)
┃   │
┃   ├────── [Machine learning toolbox](ml.ipynb)
┃   │
┃   └────── [Web server](index.php)
┃ 
```