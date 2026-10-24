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

func (p *Product) Restock(amount int) {
	p.Stock += amount
}

func main() {
	product := Product{Name: "Coffee", Price: 450, Stock: 10}
	fmt.Printf("Before: %d\n", product.Stock)
	product.Restock(5)
	fmt.Printf("After pointer receiver: %d\n", product.Stock)
}
