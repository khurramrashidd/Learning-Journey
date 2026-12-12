# 🌐 Go REST API Web Server (Day 8)

A lightweight **REST API Web Server built entirely with Go's standard library**. This project demonstrates how to set up an HTTP server, handle routing, and process GET and POST requests with JSON payloads.

This project is part of my **Go learning journey (Day 8 Project)**, marking the transition from CLI tools to backend web development!

---

## 🚀 Features

* Native HTTP server using `net/http`
* In-memory database (slice of Structs)
* RESTful routing for GET and POST methods
* JSON encoding and decoding natively

---

## 🛠 Built With

* **Go (Golang)**
* Standard Library (`net/http`, `encoding/json`, `fmt`, `log`)

---

## 📂 Project Structure

```text
go_08_rest_api/
│
├── main.go
├── go.mod
├── README.md
```

---

## ⚙️ Installation & Usage

### 1. Clone the repository

```bash
git clone [https://github.com/yourusername/go_08_rest_api.git](https://github.com/yourusername/go_08_rest_api.git)
```

### 2. Navigate and Run

```bash
cd go_08_rest_api
go run main.go
```

The server will start on port `8080`.

---

## 📡 API Endpoints

### 1. Get all books
* **Method:** `GET`
* **URL:** `http://localhost:8080/api/books`
* **Response:** JSON array of books.

### 2. Add a new book
* **Method:** `POST`
* **URL:** `http://localhost:8080/api/books`
* **Body (JSON):**
```json
{
  "id": "2",
  "title": "Clean Code",
  "author": "Robert C. Martin"
}
```

*(You can test the POST request using tools like Postman, cURL, or Thunder Client).*

---

## 🧠 Concepts Practiced

* **HTTP Servers:** Using `http.ListenAndServe` to keep a web server running.
* **Routing:** Using `http.HandleFunc` to map URLs to specific Go functions.
* **Request Methods:** Inspecting `r.Method` to distinguish between GET and POST.
* **JSON Encoding/Decoding:** Translating Go structs to JSON streams (`json.NewEncoder`) and parsing incoming JSON into structs (`json.NewDecoder`).

---

## 🔮 Future Improvements

* Add persistent database storage (PostgreSQL or SQLite).
* Implement a formal router like `gorilla/mux` or `chi` for cleaner path variables.
* Add PUT and DELETE methods to complete the CRUD operations.

---

## 📜 License

This project is open source and available under the **MIT License**.

---

## 👨‍💻 Author

**Khurram Rashid** B.Tech Computer Science Engineering  
Amity University Mumbai
