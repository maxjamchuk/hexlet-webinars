package main

import "fmt"

type Manufacturer struct {
	Country string
}

type Product struct {
	Name  string
	Price int
	Stock int
	Maker Manufacturer
}

type EmbeddedProduct struct {
	Name  string
	Price int
	Stock int
	Manufacturer
}

func main() {
	product := Product{
		Name: "Coffee", Price: 450, Stock: 10,
		Maker: Manufacturer{Country: "Kazakhstan"},
	}
	embedded := EmbeddedProduct{
		Name: "Tea", Price: 250, Stock: 4,
		Manufacturer: Manufacturer{Country: "Kazakhstan"},
	}

	fmt.Printf("Named: %s\n", product.Maker.Country)
	fmt.Printf("Embedded: %s\n", embedded.Country)
}
