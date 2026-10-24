package main

import "fmt"

type Product struct {
	Name  string
	Price int
	Stock int
}

func main() {
	var empty Product
	partial := Product{Name: "Coffee", Price: 450}

	fmt.Printf("Zero product: name=%q price=%d stock=%d\n", empty.Name, empty.Price, empty.Stock)
	fmt.Printf("Partial product: name=%q price=%d stock=%d\n", partial.Name, partial.Price, partial.Stock)
}
