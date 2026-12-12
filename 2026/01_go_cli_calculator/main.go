package main

import (
	"fmt"
)

func add(a, b float64) float64 {
	return a + b
}

func subtract(a, b float64) float64 {
	return a - b
}

func multiply(a, b float64) float64 {
	return a * b
}

func divide(a, b float64) float64 {
	if b == 0 {
		fmt.Println("Error: Division by zero")
		return 0
	}
	return a / b
}

func main() {
	var choice int
	var num1, num2 float64

	fmt.Println("==== GO CLI CALCULATOR ====")
	fmt.Println("1. Add")
	fmt.Println("2. Subtract")
	fmt.Println("3. Multiply")
	fmt.Println("4. Divide")
	fmt.Print("Enter choice: ")
	fmt.Scanln(&choice)

	fmt.Print("Enter first number: ")
	fmt.Scanln(&num1)

	fmt.Print("Enter second number: ")
	fmt.Scanln(&num2)

	switch choice {
	case 1:
		fmt.Println("Result:", add(num1, num2))
	case 2:
		fmt.Println("Result:", subtract(num1, num2))
	case 3:
		fmt.Println("Result:", multiply(num1, num2))
	case 4:
		fmt.Println("Result:", divide(num1, num2))
	default:
		fmt.Println("Invalid choice")
	}
}