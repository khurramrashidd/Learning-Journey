package main

import (
	"fmt"
)

func main() {
	var num1, num2 float64
	var op string

	fmt.Println("----- CLI Calculator in Go -----")

	// Input first number
	fmt.Print("Enter first number: ")
	fmt.Scanln(&num1)

	// Input operator
	fmt.Print("Enter operator (+ - * /): ")
	fmt.Scanln(&op)

	// Input second number
	fmt.Print("Enter second number: ")
	fmt.Scanln(&num2)

	// Calculate result
	switch op {
	case "+":
		fmt.Println("Result:", num1+num2)
	case "-":
		fmt.Println("Result:", num1-num2)
	case "*":
		fmt.Println("Result:", num1*num2)
	case "/":
		if num2 == 0 {
			fmt.Println("Error: Cannot divide by zero!")
		} else {
			fmt.Println("Result:", num1/num2)
		}
	default:
		fmt.Println("Invalid operator!")
	}
}
