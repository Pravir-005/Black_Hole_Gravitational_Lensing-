# 🌌 Black Hole Gravitational Lensing Simulation

A real-time physics simulation of **gravitational lensing around a black hole** built using Python and Pygame.

This project visually demonstrates:

- Event Horizon
- Accretion Disk Rotation
- Einstein Ring
- Gravitational Light Bending
- Star Field Distortion

---

## 🚀 Demo

![Simulation Demo](assets/) 

---

## 🧠 Physics Concepts Implemented

### 1️⃣ Gravitational Lensing
Light from background stars bends due to intense gravity near the black hole.

Distortion formula used:

```
distortion = LENS_STRENGTH / r
```

Where:
- `r` = distance from black hole center
- `LENS_STRENGTH` = gravitational intensity factor

---

### 2️⃣ Event Horizon
The region beyond which light cannot escape.

- Rendered as a dark circular region
- Includes glow effect using alpha blending

---

### 3️⃣ Accretion Disk
Rotating plasma disk simulated using polar coordinates:

```
x = center_x + r * cos(angle)
y = center_y + r * sin(angle)
```

---

### 4️⃣ Einstein Ring
Circular light ring created due to gravitational lens symmetry.

---

## 🛠️ Tech Stack

- Python 3.x
- Pygame
- NumPy
- Math

---

## 📂 Project Structure

```
black-hole-lensing/
│
├── main.py
├── requirements.txt
├── README.md
│
└── assets/
    └── demo.gif
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/black-hole-lensing.git
cd black-hole-lensing
```

### 2️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 3️⃣ Run the simulation

```
python main.py
```

---

## 🎯 Features

✔ Real-time star field distortion  
✔ Rotating accretion disk  
✔ Event horizon glow effect  
✔ Einstein ring  
✔ 60 FPS smooth animation  

---

## 📈 Future Improvements

- Relativistic Doppler Effect
- Photon sphere simulation
- Kerr (Rotating) Black Hole physics
- Ray tracing implementation
- GPU acceleration

---

## 👨‍💻 Author

***Pravir Nihar Maity***  
CSE Student | ML Enthusiast | Space Physics Club Head  
Passionate about black holes, time dilation & warp physics.

---

## 📜 License

This project is licensed under the MIT License.
