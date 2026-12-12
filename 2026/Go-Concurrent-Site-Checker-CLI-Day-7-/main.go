package main

import (
	"fmt"
	"net/http"
	"time"
)

// checkLink pings a website and sends a status message into the channel
func checkLink(link string, c chan string) {
	// Make a simple HTTP GET request
	_, err := http.Get(link)
	
	if err != nil {
		// Send a message INTO the channel indicating failure
		c <- "❌ [" + link + "] appears to be down!"
		return
	}
	
	// Send a message INTO the channel indicating success
	c <- "✅ [" + link + "] is up and running!"
}

func main() {
	fmt.Println("🌐 Concurrent Website Status Checker")
	fmt.Println("--------------------------------------------------")

	// List of websites we want to check
	links := []string{
		"https://google.com",
		"https://github.com",
		"https://stackoverflow.com",
		"https://go.dev",
		"https://pkg.go.dev",
	}

	// Create a channel of type string to communicate between our Goroutines
	c := make(chan string)

	// Record the start time to see how fast concurrency is
	start := time.Now()

	// Loop through the links and launch a new Goroutine for each one
	for _, link := range links {
		// The 'go' keyword starts a new concurrent thread
		go checkLink(link, c)
	}

	// Listen to the channel and print the results as they come in
	// We wait for exactly len(links) messages because we sent that many requests
	for i := 0; i < len(links); i++ {
		fmt.Println(<-c) // Receive message FROM the channel and print it
	}

	// Calculate and print the total time taken
	duration := time.Since(start)
	fmt.Println("--------------------------------------------------")
	fmt.Printf("⏱️  All checks completed in: %v\n", duration)
}