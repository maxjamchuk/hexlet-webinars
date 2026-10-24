package main

import "testing"

func TestNewProduct(t *testing.T) {
	product := NewProduct("Tea", 250)
	if product.Name != "Tea" || product.Price != 250 || product.Stock != 0 {
		t.Fatalf("NewProduct() = %+v, want Tea with price 250 and zero stock", product)
	}
	product.Restock(4)
	if product.Stock != 4 {
		t.Fatalf("Stock after Restock(4) = %d, want 4", product.Stock)
	}
}
