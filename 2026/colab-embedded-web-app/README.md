# 🌐 Embedded Full-Stack Web Engine (Colab/Python)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]
[![Tech Stack: HTML/JS](https://img.shields.io/badge/Frontend-Vanilla_JS-yellow.svg)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)

## 📌 Project Overview
This project bridges the gap between backend data science environments and frontend web development. It demonstrates how to architect, style, and inject a complete, interactive Single Page Application (SPA) directly into the output cell of a Google Colab / Jupyter Notebook.

The application itself is a **JavaScript-powered Neural Network Visualizer**. It utilizes the HTML5 Canvas API to render network architecture and mathematical graphs, alongside a custom JavaScript animation loop to simulate asynchronous data flowing through hidden layers in real-time.

## 🛠️ Core Technologies & Skills Demonstrated
* **Frontend UI/UX:** Structuring a clean, responsive layout using modern CSS3 (Flexbox, gradients, shadow-DOM aesthetics).
* **JavaScript Graphics Engine:** Utilizing the HTML5 `<canvas>` API and the `requestAnimationFrame` loop to build a high-performance, 60fps data visualization tool from scratch without external libraries.
* **Backend-to-Frontend Injection:** Using Python's `IPython.display` module to render complex DOM elements and execute browser-side scripts dynamically inside a cloud computing environment.
* **Event-Driven Programming:** Implementing interactive user controls (button click listeners) that interact dynamically with the running JavaScript animation state.

## 🏗️ Execution Flow
1. **Python Shell:** The script stores the entire frontend application architecture (HTML structure, CSS styling, and JS logic) as a multi-line formatted string.
2. **DOM Injection:** The `IPython` module forces the Colab notebook to parse the string as raw HTML rather than text, creating an encapsulated browser window within the cell output.
3. **JS Initialization:** The browser mounts the `<canvas>` element and initializes the coordinate geometry for the nodes.
4. **Animation Loop:** The `animate()` function recursively calls itself, painting glowing data packets, calculating linear interpolation between nodes, and wiping the canvas frame-by-frame to create movement.

## 🚀 How to Run the Project
1. Open the `.ipynb` file in **Google Colab**.
2. Run the single Python cell.
3. The interactive web interface will immediately render below the code block. Click the **"Trigger Data Pulse"** button to interact with the JavaScript engine directly from your Python notebook!
