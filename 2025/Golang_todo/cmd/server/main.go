package main

import (
	"log"
	"net/http"

	"github.com/gorilla/mux"
	"go-todo/internal/todo"
)

func main() {
	r := mux.NewRouter()

	todoService := todo.NewService()
	todoHandler := todo.NewHandler(todoService)

	r.HandleFunc("/todos", todoHandler.GetTodos).Methods("GET")
	r.HandleFunc("/todos", todoHandler.CreateTodo).Methods("POST")

	// Serve UI
	r.PathPrefix("/").Handler(http.FileServer(http.Dir("./static/")))

	log.Println("Server running on :8080")
	http.ListenAndServe(":8080", r)
}
