package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

// convertTemperature converts a temperature value from one unit to another.
// Supported units: C (Celsius), F (Fahrenheit), K (Kelvin)
func convertTemperature(value float64, fromUnit, toUnit string) (float64, error) {
	fromUnit = strings.ToUpper(fromUnit)
	toUnit = strings.ToUpper(toUnit)

	// First: convert from source unit to Celsius
	var inCelsius float64

	switch fromUnit {
	case "C":
		inCelsius = value
	case "F":
		inCelsius = (value - 32) * 5 / 9
	case "K":
		inCelsius = value - 273.15
	default:
		return 0, fmt.Errorf("unsupported source unit: %s", fromUnit)
	}

	// Then: convert from Celsius to target unit
	switch toUnit {
	case "C":
		return inCelsius, nil
	case "F":
		return (inCelsius*9/5 + 32), nil
	case "K":
		return inCelsius + 273.15, nil
	default:
		return 0, fmt.Errorf("unsupported target unit: %s", toUnit)
	}
}

func main() {
	reader := bufio.NewReader(os.Stdin)

	fmt.Println("======================================")
	fmt.Println("        Temperature Converter")
	fmt.Println("        (Celsius, Fahrenheit, Kelvin)")
	fmt.Println("======================================")
	fmt.Println("Type 'q' at any prompt to exit.")
	fmt.Println()

	for {
		// Read temperature value
		valueStr, ok := readLine(reader, "Enter temperature value: ")
		if !ok {
			fmt.Println("Goodbye!")
			return
		}

		value, err := strconv.ParseFloat(valueStr, 64)
		if err != nil {
			fmt.Println("❌ Invalid number. Please enter a valid numeric value.")
			fmt.Println()
			continue
		}

		// Read source unit
		fromUnit, ok := readLine(reader, "Enter source unit (C/F/K): ")
		if !ok {
			fmt.Println("Goodbye!")
			return
		}

		// Read target unit
		toUnit, ok := readLine(reader, "Enter target unit (C/F/K): ")
		if !ok {
			fmt.Println("Goodbye!")
			return
		}

		// Perform conversion
		result, err := convertTemperature(value, fromUnit, toUnit)
		if err != nil {
			fmt.Println("❌ Error:", err)
			fmt.Println()
			continue
		}

		fmt.Printf("✅ %.2f %s = %.2f %s\n\n",
			value, strings.ToUpper(fromUnit),
			result, strings.ToUpper(toUnit),
		)

		// Ask if user wants another conversion
		again, ok := readLine(reader, "Do you want to convert another value? (y/n): ")
		if !ok || strings.ToLower(again) == "n" {
			fmt.Println("Goodbye!")
			return
		}
		fmt.Println()
	}
}

// readLine shows a prompt and reads a trimmed line.
// Returns (input, true) normally, or ("", false) if user typed 'q' or 'Q'.
func readLine(reader *bufio.Reader, prompt string) (string, bool) {
	fmt.Print(prompt)
	text, err := reader.ReadString('\n')
	if err != nil {
		return "", false
	}
	text = strings.TrimSpace(text)
	if strings.EqualFold(text, "q") {
		return "", false
	}
	return text, true
}
