package main

import (
	"log"
	"net/http"

	"github.com/joho/godotenv"
	"gift-suggester/internal/web"
)

func main() {
	godotenv.Load()

	log.Println("🚀 Gift Suggester running at http://localhost:8080")

	mux := http.NewServeMux()
	mux.HandleFunc("/", web.HandleIndex)
	mux.HandleFunc("/suggest", web.HandleSuggest)

	log.Fatal(http.ListenAndServe(":8080", mux))
}
