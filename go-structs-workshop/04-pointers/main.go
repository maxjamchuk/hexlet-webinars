package main

import "fmt"

type Product struct {
	Name  string
	Price int
	Stock int
}

func increaseStock(product *Product, amount int) {
	// Для поля указателя Go сам разыменовывает product.
	product.Stock += amount
}

func main() {
	product := Product{Name: "Coffee", Price: 450, Stock: 10}
	fmt.Printf("Before: %d\n", product.Stock)
	increaseStock(&product, 5)
	fmt.Printf("After: %d\n", product.Stock)
}
