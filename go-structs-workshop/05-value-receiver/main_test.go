package main

import "testing"

func TestValueReceiverDoesNotRestockOriginal(t *testing.T) {
	product := Product{Name: "Coffee", Price: 450, Stock: 10}
	product.Restock(5)
	if product.Stock != 10 {
		t.Fatalf("Stock = %d, want 10", product.Stock)
	}
	if got := product.Label(); got != "Coffee (450 KZT)" {
		t.Fatalf("Label() = %q, want %q", got, "Coffee (450 KZT)")
	}
}
