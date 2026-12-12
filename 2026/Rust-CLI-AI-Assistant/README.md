# 🦀 Rust CLI AI Assistant (Gemini 3 Flash)

A powerful **Command Line AI Assistant written in Rust** that interacts with the **Google Gemini API (gemini-3-flash-preview model)** to generate intelligent responses.

This tool allows users to ask questions and receive AI-generated answers directly in the terminal.

This project is part of my **Rust learning journey (Day 12 Project)**.

---

## 🚀 Features

* Uses **Gemini 3 Flash Preview model**
* Accepts user prompts via CLI
* Displays AI-generated responses instantly
* Secure API key handling using `.env`
* Lightweight and fast CLI tool

---

## 🛠 Built With

* **Rust**
* `reqwest` (HTTP requests)
* `serde` & `serde_json`
* `dotenv` (environment variable management)
* Google Gemini API

---

## 📂 Project Structure

```text
12_ai_cli/
│
├── Cargo.toml
├── Cargo.lock
│
├── src/
│   └── main.rs
│
├── .gitignore
├── .env          # (not pushed to GitHub)
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/rust-ai-cli.git
```

### 2. Navigate into the folder

```bash
cd rust-ai-cli
```

### 3. Build the project

```bash
cargo build
```

---

## 🔑 Setup API Key (IMPORTANT)

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_actual_api_key_here
```

⚠️ Do NOT share or commit this file.

---

## ▶️ Usage

Run the program:

```bash
cargo run
```

Enter your prompt when asked.

---

## 📸 Example

<img width="929" height="550" alt="image" src="https://github.com/user-attachments/assets/1a2535ca-cdc9-47ac-a970-ff2d35c8f23b" />



---

## 🧠 Concepts Practiced

* API integration in Rust
* Secure environment variable handling
* JSON parsing with `serde`
* CLI input/output
* HTTP POST requests
* AI model interaction

---

## 🔐 Security Best Practices

* API keys are stored in `.env`
* `.env` is excluded using `.gitignore`
* `.env.example` is provided for safe sharing

---

## 🔮 Future Improvements

* Add conversation memory (chat mode)
* Support streaming responses
* Add CLI arguments (`--prompt`)
* Support multiple AI models
* Save chat history

---

## 📜 License

This project is open source and available under the **MIT License**.

---

## 👨‍💻 Author

**Khurram Rashid**  
B.Tech Computer Science Engineering  
Amity University Mumbai
