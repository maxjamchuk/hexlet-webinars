package main

import "testing"

func TestRangeValueIsACopy(t *testing.T) {
	products := []Product{{Name: "Coffee", Price: 450, Stock: 10}}
	for _, product := range products {
		product.Stock += 5
	}
	if products[0].Stock != 10 {
		t.Fatalf("Stock after range value update = %d, want 10", products[0].Stock)
	}
	for i := range products {
		products[i].Stock += 5
	}
	if products[0].Stock != 15 {
		t.Fatalf("Stock after index update = %d, want 15", products[0].Stock)
	}
}
