# 🦀 Rust CLI Pomodoro Timer

A simple **Command Line Pomodoro Timer written in Rust** that helps you stay productive using the Pomodoro technique.

It runs a work session followed by a short break directly in your terminal.

This project is part of my **Rust learning journey (Day 9 Project)**.

---

## 🚀 Features

* 25-minute work timer
* 5-minute break timer
* Live countdown in terminal
* Simple and clean CLI interface
* Lightweight and fast

---

## 🛠 Built With

* **Rust**
* Rust Standard Library (`std::thread`, `std::time`, `std::io`)

---

## 📂 Project Structure

```text
9_pomodoro_timer/
│
├── Cargo.toml
├── Cargo.lock
│
└── src
    └── main.rs
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/rust-pomodoro-timer.git
```

### 2. Navigate into the folder

```bash
cd rust-pomodoro-timer
```

### 3. Build the project

```bash
cargo build
```

---

## ▶️ Usage

Run the program:

```bash
cargo run
```

Press ENTER to start the timer.

---

## 📸 Example

```
Rust CLI Pomodoro Timer

Press ENTER to start...

Work Session started for 25 minutes
Time Left: 24:59

Break Time started for 5 minutes

Pomodoro cycle complete!
```

---

## 🧠 Concepts Practiced

* Time handling with `Duration`
* Thread sleeping (`thread::sleep`)
* Loops and countdown logic
* CLI output formatting

---

## 🔮 Future Improvements

* Custom timer durations
* Multiple Pomodoro cycles
* Sound notification
* Pause/resume feature

---

## 📜 License

MIT License

---

## 👨‍💻 Author

**Khurram Rashid**  
B.Tech Computer Science Engineering  
Amity University Mumbai
