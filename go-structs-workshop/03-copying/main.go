package main

import "fmt"

type Product struct {
	Name  string
	Price int
	Stock int
}

func main() {
	original := Product{Name: "Coffee", Price: 450, Stock: 10}
	copy := original
	copy.Stock = 3

	fmt.Printf("Original stock: %d\n", original.Stock)
	fmt.Printf("Copy stock: %d\n", copy.Stock)
}
