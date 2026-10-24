package main

import "fmt"

type Product struct {
	Name  string
	Price int
	Stock int
}

func main() {
	coffee := Product{Name: "Coffee", Price: 450, Stock: 10}
	sameCoffee := Product{Name: "Coffee", Price: 450, Stock: 10}
	fmt.Printf("Equal: %t\n", coffee == sameCoffee)

	sameCoffee.Stock = 3
	fmt.Printf("After stock change: %t\n", coffee == sameCoffee)
}
