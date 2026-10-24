package main

import "fmt"

type Product struct {
	Name  string
	Price int
	Stock int
}

func NewProduct(name string, price int) Product {
	return Product{Name: name, Price: price}
}

func (p *Product) Restock(amount int) {
	p.Stock += amount
}

func main() {
	product := NewProduct("Coffee", 450)
	fmt.Printf("Created: %s, stock=%d\n", product.Name, product.Stock)
	product.Restock(10)
	fmt.Printf("After restock: %s, stock=%d\n", product.Name, product.Stock)
}
