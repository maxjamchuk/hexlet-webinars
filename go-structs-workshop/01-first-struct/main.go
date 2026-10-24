package main

import "fmt"

type Product struct {
	Name  string
	Price int
	Stock int
}

func main() {
	product := Product{
		Name:  "Coffee",
		Price: 450,
		Stock: 10,
	}

	fmt.Printf("Product: %s, price=%d, stock=%d\n", product.Name, product.Price, product.Stock)
	product.Stock = 15
	fmt.Printf("After update: %s, stock=%d\n", product.Name, product.Stock)
}
