package main

import (
	"encoding/json"
	"fmt"
	"log"
	"net/http"
)

// Book struct defines our data model
type Book struct {
	ID     string `json:"id"`
	Title  string `json:"title"`
	Author string `json:"author"`
}

// In-memory database
var books []Book

// Handler to return all books (GET request)
func getBooks(w http.ResponseWriter, r *http.Request) {
	// Set the header to indicate we are sending JSON
	w.Header().Set("Content-Type", "application/json")
	// Encode the slice of books into JSON and send it via the response writer
	json.NewEncoder(w).Encode(books)
}

// Handler to add a new book (POST request)
func createBook(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Content-Type", "application/json")
	var newBook Book
	
	// Decode the incoming JSON body into our struct
	err := json.NewDecoder(r.Body).Decode(&newBook)
	if err != nil {
		http.Error(w, "Invalid input", http.StatusBadRequest)
		return
	}

	// Add to our "database"
	books = append(books, newBook)
	
	// Return the newly created book as confirmation
	json.NewEncoder(w).Encode(newBook)
}

func main() {
	// Seed our in-memory database with one book
	books = append(books, Book{ID: "1", Title: "The Go Programming Language", Author: "Alan A. A. Donovan"})

	// Set up our main API route
	http.HandleFunc("/api/books", func(w http.ResponseWriter, r *http.Request) {
		// Route traffic based on the HTTP Method
		if r.Method == "GET" {
			getBooks(w, r)
		} else if r.Method == "POST" {
			createBook(w, r)
		} else {
			// Reject any other methods like PUT or DELETE for now
			http.Error(w, "Method not allowed", http.StatusMethodNotAllowed)
		}
	})

	// Start the server
	fmt.Println("🚀 Server is running on port 8080...")
	fmt.Println("➡️  Test GET: Open your browser and go to http://localhost:8080/api/books")
	
	// ListenAndServe blocks forever, keeping the server alive
	log.Fatal(http.ListenAndServe(":8080", nil))
}