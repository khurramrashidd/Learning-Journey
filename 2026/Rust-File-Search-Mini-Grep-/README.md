# 🔎 Rust File Search (Mini Grep)

A simple **command-line file search tool written in Rust**.
This program searches for a specific word inside a text file and prints all matching lines.

The project is inspired by the **mini-grep example from the Rust Book** and helps beginners understand file handling, command-line arguments, and string searching in Rust.

---

## 🚀 Features

* Search for a word inside a text file
* Displays lines containing the search query
* Simple CLI interface
* Lightweight and fast
* Beginner-friendly Rust project

---

## 🛠 Built With

* **Rust**
* Rust Standard Library

---

## 📂 Project Structure

```text
file_search/
│
├── Cargo.toml
├── Cargo.lock
├── sample.txt
└── src
    └── main.rs
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/rust-file-search.git
```

### 2. Navigate to the project folder

```bash
cd rust-file-search
```

### 3. Build the project

```bash
cargo build
```

---

## ▶️ Usage

Run the program using:

```bash
cargo run -- <search_word> <filename>
```

Example:

```bash
cargo run -- Rust sample.txt
```

Example `sample.txt` file:

```
Rust is fast
Rust is memory safe
I love Rust
Learning Rust is fun
```

Output:

```
Rust is fast
Rust is memory safe
I love Rust
Learning Rust is fun
```

---

## 🧠 Concepts Practiced

This project demonstrates several important Rust concepts:

* Command line arguments (`std::env`)
* File reading (`std::fs`)
* Iterators
* String searching
* Error handling
* Basic CLI tool development

---

## 🔮 Future Improvements

Possible improvements to the project:

* Case-insensitive search
* Show line numbers
* Highlight matching words
* Support multiple file search
* Add colored terminal output

---

## 📜 License

This project is open-source and available under the **MIT License**.

---

## 👨‍💻 Author

**Khurram Rashid**
B.Tech Computer Science Engineering
Amity University
