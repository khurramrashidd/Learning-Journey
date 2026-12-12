# 📱 Hybrid Android UI Simulator & IoT Dashboard

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]
[![UI: Material Design](https://img.shields.io/badge/UI-Material_Design-blue.svg)](https://m3.material.io/)

## 📌 Project Overview
This project demonstrates mobile-first software engineering and hybrid application architecture. Because Google Colab environments lack the hardware virtualization required for native Android Studio emulators (AVD), this project bypasses that limitation by injecting a custom Progressive Web App (PWA) directly into the notebook's output layer.

The project renders a to-scale, interactive Android device frame and runs a **Smart Home IoT Dashboard** inside of it. It showcases an understanding of mobile layout constraints, component-based UI design, and asynchronous state management.

## 🛠️ Core Concepts & Technologies Demonstrated
* **Mobile-First Layouts:** Utilized CSS Flexbox to strictly adhere to standard Android viewports (360x700), implementing fluid content areas and static App/Status bars.
* **Material Design Architecture:** Designed UI components following Google's Material Dark Mode specs, including elevated cards, rounded corners (radii), and touch-friendly toggle targets.
* **Hybrid App Mechanics:** Demonstrated the foundational logic used by frameworks like React Native and Apache Cordova—running HTML/JS interaction engines within constrained mobile wrappers.
* **Event-Driven State Management:** JavaScript event listeners dynamically handle user touch inputs to update the simulated hardware state (e.g., toggling virtual lights triggers CSS shadow DOM updates to simulate room brightness).

## 🏗️ Application Features
* **System UI Integration:** A live JavaScript-powered system clock integrated into the simulated Android Status Bar.
* **Interactive Lighting Control:** A custom CSS toggle switch that interacts with the DOM to physically change the "room" lighting state in the app.
* **Climate Range Slider:** HTML5 range inputs connected to real-time DOM element text updates.
* **Security System Logic:** A binary state toggle demonstrating standard application boolean logic (Armed/Disarmed).

## 🚀 How to Run the Prototype
1. Open the `.ipynb` file in **Google Colab**.
2. Run the single Python cell.
3. The notebook will automatically execute the Python `IPython.display` module, mounting the simulated Android device on your screen. You can interact with the toggles and sliders using your mouse (simulated touch input).
