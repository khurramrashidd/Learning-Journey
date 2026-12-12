# 🔐 Rust Password Generator

A simple **Command Line Password Generator** built with Rust.
This tool generates secure random passwords based on a user-specified length using the `rand` crate.

---

## 📌 Features

* Generate secure random passwords
* User-defined password length
* Includes:

  * Uppercase letters
  * Lowercase letters
  * Numbers
  * Special characters
* Simple CLI interface
* Fast and lightweight

---

## 🛠 Built With

* **Rust**
* **rand crate**

---

## 📂 Project Structure

```
password_generator/
│
├── Cargo.toml
├── Cargo.lock
└── src
    └── main.rs
```

---

## ⚙️ Installation

1. Clone the repository

```
git clone https://github.com/yourusername/password_generator.git
```

2. Navigate into the project

```
cd password_generator
```

3. Build the project

```
cargo build
```

---

## ▶️ Usage

Run the program:

```
cargo run
```

Example:

```
Enter password length:
12

Generated Password: k@9Pq$A1zL!3
```

---

## 📦 Dependencies

Add the following to `Cargo.toml`:

```
[dependencies]
rand = "0.8"
```

---

## 🧠 How It Works

1. The program asks the user for the desired password length.
2. It uses a predefined character set including letters, numbers, and symbols.
3. A random character is selected repeatedly until the required length is reached.
4. The generated password is printed to the terminal.

---

## 🚀 Future Improvements

* Add command line flags (`--length`, `--symbols`, `--numbers`)
* Password strength indicator
* Option to generate multiple passwords
* Copy generated password to clipboard
* Export passwords to file

---

## 📜 License

This project is open source and available under the **MIT License**.

---

## 👨‍💻 Author

Khurram Rashid

