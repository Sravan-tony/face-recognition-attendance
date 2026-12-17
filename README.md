<!-- ironman-theme -->
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2B0000,50:8B0000,100:C62828&height=120&section=header" width="100%" alt="" />

<img src="https://raw.githubusercontent.com/Sravan-tony/Sravan-tony/main/assets/arc-reactor.svg" width="80" alt="Arc reactor" />

<h1>Face Recognition Attendance System</h1>

Contactless classroom attendance: register students once, then the camera marks everyone present automatically.

![Python](https://img.shields.io/badge/-Python-B71C1C?style=flat-square) ![OpenCV](https://img.shields.io/badge/-OpenCV-B71C1C?style=flat-square) ![dlib](https://img.shields.io/badge/-dlib-B71C1C?style=flat-square) ![scikit-learn](https://img.shields.io/badge/-scikit--learn-B71C1C?style=flat-square) ![Computer Vision](https://img.shields.io/badge/-Computer%20Vision-B71C1C?style=flat-square)

</div>

<!-- TODO: record a 10–20 s demo, save it as docs/demo.gif, then add this line here:
![Demo](docs/demo.gif) -->

## Mission briefing · Overview
Each face is converted to a 128-dimensional embedding by a deep ResNet (dlib via `face_recognition`). A linear SVM trained on those embeddings identifies registered students; low-probability matches are rejected as *Unknown*. Attendance is written once per student per day, and a report script computes attendance percentage across days.

## Capabilities · Features
- Guided registration: captures 20 images per student, only when exactly one face is visible
- Deep face embeddings + SVM classifier with cross-validated accuracy
- Unknown-face rejection by probability threshold
- Daily CSV sheet, duplicate-free, with timestamps
- Report: days present, percentage, and a below-75 % flag per student

## Systems diagram · Architecture
```mermaid
flowchart TD
  C[Camera] --> D[Face detection HOG]
  D --> E[128-D embedding ResNet]
  E --> S[SVM classifier]
  S --> T{"p > 0.6?"}
  T -- yes --> A[attendance_YYYY-MM-DD.csv]
  T -- no --> U[Unknown]
  A --> R[report.py -> attendance_report.csv]
```

## Boot sequence · Getting started
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt     # dlib needs cmake + a C++ compiler
```

## Flight controls · Usage
```bash
python register.py 101 "Asha Rao"
python register.py 102 "Vikram S"
python train.py
python attendance.py      # q to quit
python report.py
```

## Blueprint · Project structure
```
register.py     capture face images for a student
train.py        embeddings + SVM training
attendance.py   live recognition and marking
report.py       attendance percentage report
students.csv    roll -> name (created on first registration)
```

## Engineering notes · Design decisions
- **Embeddings + SVM instead of training a CNN**: adding a student only needs a few seconds of retraining, not GPU hours.
- **Probability threshold** for unknown faces, because a closed-set classifier would otherwise always pick *someone*.
- Frames processed at half resolution to keep real-time speed on a laptop CPU.
- Registration rejects frames with zero or multiple faces so the training data stays clean.

## Diagnostics · Testing
Manual test protocol: register N people, run with each person and with an unregistered person; record accuracy and false-accept rate in the table below.

## Flight data · Results
<!-- TODO: fill with your own measurements after running the project -->
| Metric | Value |
|---|---|
| Students registered | _TODO_ |
| Cross-validated accuracy (train.py) | _TODO_ |
| Live recognition accuracy | _TODO_ |
| Unknown-person false accepts | _TODO_ |
| FPS on my machine | _TODO_ |

## Debrief · Challenges & what I learned
<!-- TODO: write 3–4 bullets in your own words: what broke, how you debugged it, what you'd do differently.
     Interviewers ask about this section more than any other. -->
-
-
-

## Next upgrades · Future work
- Liveness / anti-spoofing check (blink or depth)
- Web dashboard for teachers
- Run on a Raspberry Pi at the classroom door

## Other suits · Related
Part of my [embedded & AI project collections](https://github.com/Sravan-tony/raspberry-pi-iot-projects): [Arduino](https://github.com/Sravan-tony/arduino-projects) · [Raspberry Pi & IoT](https://github.com/Sravan-tony/raspberry-pi-iot-projects) · [AI & ML](https://github.com/Sravan-tony/ai-ml-projects)

## License
MIT

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:C62828,50:8B0000,100:2B0000&height=80&section=footer" width="100%" alt="" />

</div>
