# Python Mini-Projects: Chat App & BMI Calculator

This repository contains two distinct Python applications: a multi-user command-line chat application and a graphical Body Mass Index (BMI) calculator. 

## Projects Overview

### 1. Multi-User Chat Application
A simple client-server chat application built using Python's standard `socket` and `threading` libraries. It allows multiple clients to connect to a central server and broadcast messages to each other in real-time.

* **`server.py`**: The server script that binds to `127.0.0.1` on port `8000`. It listens for incoming connections, manages a list of connected clients and their nicknames, and handles broadcasting messages to the chat room.
* **`client.py`**: The client script that connects to the server. It prompts the user to choose a nickname and uses separate threads for sending and receiving messages simultaneously, ensuring a smooth chatting experience.

### 2. GUI BMI Calculator
A graphical desktop application built with Python's `tkinter` library that calculates a user's Body Mass Index (BMI).

* **`gui_bmi.py`**: The standalone GUI script. It provides a user-friendly interface to input your name, height (in cm), and weight (in kg). Upon clicking calculate, it displays the BMI value and categorizes the result (e.g., Underweight, Normal Range, Overweight, Obese).

## Prerequisites

* **Python 3.x**: Ensure Python is installed on your machine.
* **Tkinter**: This is the standard GUI library for Python and typically comes pre-installed with most standard Python distributions.
