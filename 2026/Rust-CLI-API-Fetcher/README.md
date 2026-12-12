# 🦀 Rust CLI API Fetcher

A simple **Command Line API Fetcher written in Rust** that retrieves and displays live data from a public API.

This tool fetches random user data including name, email, and country directly from the internet.

This project is part of my **Rust learning journey (Day 11 Project)**.

---

## 🚀 Features

* Fetches live data from a public API
* Displays user information (name, email, country)
* Uses HTTP requests in Rust
* Parses JSON responses
* Simple CLI interface

---

## 🛠 Built With

* **Rust**
* `reqwest` crate (HTTP requests)
* `serde` for JSON parsing
* `serde_json`

---

## 📂 Project Structure

```text
11_api_fetcher/
│
├── Cargo.toml
├── Cargo.lock
│
└── src
    └── main.rs
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/rust-api-fetcher.git
```

### 2. Navigate into the folder

```bash
cd rust-api-fetcher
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

---

## 📸 Example

<img width="1118" height="244" alt="image" src="https://github.com/user-attachments/assets/28438189-bea1-4f22-a51a-a03189357e92" />


---

## 🧠 Concepts Practiced

* Making HTTP requests in Rust
* Parsing JSON using `serde`
* Struct deserialization
* Error handling with `Result`
* Working with external APIs

---

## 🔮 Future Improvements

* Fetch multiple users
* Add CLI arguments (number of users)
* Support different APIs
* Save output to file
* Add colored CLI output

---

## 📜 License

MIT License

---

## 👨‍💻 Author

**Khurram Rashid**  
B.Tech Computer Science Engineering  
Amity University Mumbai
