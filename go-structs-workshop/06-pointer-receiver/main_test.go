package main

import "testing"

func TestPointerReceiverRestocksOriginal(t *testing.T) {
	product := Product{Name: "Coffee", Price: 450, Stock: 10}
	product.Restock(5)
	if product.Stock != 15 {
		t.Fatalf("Stock = %d, want 15", product.Stock)
	}
}
