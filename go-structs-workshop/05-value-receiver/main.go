package main

import "fmt"

type Product struct {
	Name  string
	Price int
	Stock int
}

func (p Product) Label() string {
	return fmt.Sprintf("%s (%d KZT)", p.Name, p.Price)
}

func (p Product) Restock(amount int) {
	// p — копия: изменение её поля не сохраняется в исходном товаре.
	p.Stock += amount
}

func main() {
	product := Product{Name: "Coffee", Price: 450, Stock: 10}
	fmt.Printf("Label: %s\n", product.Label())
	fmt.Printf("Before: %d\n", product.Stock)
	product.Restock(5)
	fmt.Printf("After value receiver: %d\n", product.Stock)
}
