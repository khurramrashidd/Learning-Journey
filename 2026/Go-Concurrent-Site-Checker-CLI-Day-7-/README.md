# 🌐 Go Concurrent Site Checker CLI (Day 7)

A blazing fast **CLI-based Website Status Checker built using Go (Golang)**. This tool takes a list of URLs and checks their availability (up/down status) concurrently over the network.

This project is part of my **Go learning journey (Day 7 Project)**, introducing Go's most powerful features: **Goroutines** and **Channels**!

---

## 🚀 Features

* Checks multiple websites simultaneously, drastically reducing execution time.
* Uses Goroutines for parallel execution.
* Uses Channels for safe communication between concurrent processes.
* Calculates and displays the total execution time.

---

## 🛠 Built With

* **Go (Golang)**
* Standard Library (`net/http`, `fmt`, `time`)

---

## 📂 Project Structure

```text
go_cli_07_site_checker/
│
├── main.go
├── go.mod
├── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone [https://github.com/yourusername/go_cli_07_site_checker.git](https://github.com/yourusername/go_cli_07_site_checker.git)
```

### 2. Navigate into the folder

```bash
cd go_cli_07_site_checker
```

---

## ▶️ Usage

Run the application:

```bash
go run main.go
```

The CLI will fire off network requests to all listed websites at the exact same time and print their status as soon as they respond.

---

##  Example Output

<img width="984" height="313" alt="image" src="https://github.com/user-attachments/assets/fa1c4fe2-ff5c-49d0-bdae-ad9365591ee0" />

---

## 🧠 Concepts Practiced

* **Goroutines:** Using the `go` keyword to run functions independently and concurrently.
* **Channels:** Using `make(chan type)` to create a pipeline that safely passes data between Goroutines and the main thread.
* **Blocking Operations:** Understanding how receiving from a channel (`<-c`) blocks the main thread until a message is received.
* **Time Tracking:** Using `time.Now()` and `time.Since()` to measure performance.

---

## 🔐 Best Practices Followed

* Using Channels to prevent race conditions instead of sharing memory variables.
* Avoiding hard-coded waits (`time.Sleep`) by listening to exactly the number of expected channel messages.

---

## 🔮 Future Improvements

* Allow users to pass a custom list of URLs via a text file.
* Make the checker run continuously on a timer (e.g., check every 1 minute).
* Save the output log to a file.

---

## 📜 License

This project is open source and available under the **MIT License**.

---

## 👨‍💻 Author

**Khurram Rashid** B.Tech Computer Science Engineering  
Amity University Mumbai
```
