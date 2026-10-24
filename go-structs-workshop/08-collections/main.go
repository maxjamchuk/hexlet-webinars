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
	products := []Product{
		NewProduct("Coffee", 450),
		NewProduct("Tea", 250),
	}
	products[0].Restock(10)
	products[1].Restock(4)

	for _, product := range products {
		fmt.Printf("%s: %d\n", product.Name, product.Stock)
	}

	productsByName := map[string]Product{
		products[0].Name: products[0],
		products[1].Name: products[1],
	}
	if tea, ok := productsByName["Tea"]; ok {
		fmt.Printf("Lookup Tea: %d\n", tea.Stock)
	}
}
