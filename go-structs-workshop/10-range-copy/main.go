package main

import "fmt"

type Product struct {
	Name  string
	Price int
	Stock int
}

func main() {
	products := []Product{{Name: "Coffee", Price: 450, Stock: 10}}
	fmt.Printf("Before: %d\n", products[0].Stock)

	for _, product := range products {
		// product — копия элемента; исходный срез не меняется.
		product.Stock += 5
	}
	fmt.Printf("After range copy: %d\n", products[0].Stock)

	for i := range products {
		products[i].Stock += 5
	}
	fmt.Printf("After index update: %d\n", products[0].Stock)
}
