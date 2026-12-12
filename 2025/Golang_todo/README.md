
# 📘 Go Todo App

A simple Todo API built with Go, with a small HTML UI.

## 🚀 Features

* REST API (GET, POST)
* In-memory Todo storage
* Simple frontend (HTML + JS)
* No database required

---

## 📂 Project Structure

```
go-todo/
├── cmd/server/main.go
├── internal/todo/
├── static/index.html
├── go.mod
└── go.sum
```

---

## ▶️ How to Run

### 1. Clone the project

```bash
git clone https://github.com/yourusername/go-todo.git
cd go-todo
```

### 2. Install dependencies

```bash
go mod tidy
```

### 3. Run the server

```bash
go run ./cmd/server
```

### 4. Open in browser

```
http://localhost:8080/
```

---

## 🧪 API Endpoints

### Get Todo List

```
GET /todos
```

### Create Todo

```
POST /todos
Content-Type: application/json
{
  "task": "Your task"
}
```

---

## 📄 License

MIT License

---
