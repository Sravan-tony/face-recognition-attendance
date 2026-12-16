# Face Recognition Attendance System

Contactless classroom attendance: register students once, then the camera marks everyone present automatically.

![Python](https://img.shields.io/badge/-Python-informational) ![OpenCV](https://img.shields.io/badge/-OpenCV-informational) ![dlib](https://img.shields.io/badge/-dlib-informational) ![scikit-learn](https://img.shields.io/badge/-scikit--learn-informational) ![Computer Vision](https://img.shields.io/badge/-Computer%20Vision-informational)

![Demo](docs/demo.gif)
<!-- TODO: record a 10–20 s demo and save it as docs/demo.gif -->

## Overview
Each face is converted to a 128-dimensional embedding by a deep ResNet (dlib via `face_recognition`). A linear SVM trained on those embeddings identifies registered students; low-probability matches are rejected as *Unknown*. Attendance is written once per student per day, and a report script computes attendance percentage across days.

## Features
- Guided registration: captures 20 images per student, only when exactly one face is visible
- Deep face embeddings + SVM classifier with cross-validated accuracy
- Unknown-face rejection by probability threshold
- Daily CSV sheet, duplicate-free, with timestamps
- Report: days present, percentage, and a below-75 % flag per student

## Architecture
```mermaid
flowchart LR
  C[Camera] --> D[Face detection HOG]
  D --> E[128-D embedding ResNet]
  E --> S[SVM classifier]
  S --> T{"p > 0.6?"}
  T -- yes --> A[attendance_YYYY-MM-DD.csv]
  T -- no --> U[Unknown]
  A --> R[report.py -> attendance_report.csv]
```

## Getting started
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt     # dlib needs cmake + a C++ compiler
```

## Usage
```bash
python register.py 101 "Asha Rao"
python register.py 102 "Vikram S"
python train.py
python attendance.py      # q to quit
python report.py
```

## Project structure
```
register.py     capture face images for a student
train.py        embeddings + SVM training
attendance.py   live recognition and marking
report.py       attendance percentage report
students.csv    roll -> name (created on first registration)
```

## Design decisions
- **Embeddings + SVM instead of training a CNN**: adding a student only needs a few seconds of retraining, not GPU hours.
- **Probability threshold** for unknown faces, because a closed-set classifier would otherwise always pick *someone*.
- Frames processed at half resolution to keep real-time speed on a laptop CPU.
- Registration rejects frames with zero or multiple faces so the training data stays clean.

## Testing
Manual test protocol: register N people, run with each person and with an unregistered person; record accuracy and false-accept rate in the table below.

## Results
<!-- TODO: fill with your own measurements after running the project -->
| Metric | Value |
|---|---|
| Students registered | _TODO_ |
| Cross-validated accuracy (train.py) | _TODO_ |
| Live recognition accuracy | _TODO_ |
| Unknown-person false accepts | _TODO_ |
| FPS on my machine | _TODO_ |

## Challenges & what I learned
<!-- TODO: write 3–4 bullets in your own words: what broke, how you debugged it, what you'd do differently.
     Interviewers ask about this section more than any other. -->
-
-
-

## Future work
- Liveness / anti-spoofing check (blink or depth)
- Web dashboard for teachers
- Run on a Raspberry Pi at the classroom door

## Related
Part of my [embedded & AI project collections](https://github.com/YOUR_GITHUB_USERNAME/raspberry-pi-iot-projects): [Arduino](https://github.com/YOUR_GITHUB_USERNAME/arduino-projects) · [Raspberry Pi & IoT](https://github.com/YOUR_GITHUB_USERNAME/raspberry-pi-iot-projects) · [AI & ML](https://github.com/YOUR_GITHUB_USERNAME/ai-ml-projects)

## License
MIT
