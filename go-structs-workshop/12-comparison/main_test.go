package main

import "testing"

func TestProductComparison(t *testing.T) {
	first := Product{Name: "Coffee", Price: 450, Stock: 10}
	second := Product{Name: "Coffee", Price: 450, Stock: 10}
	if first != second {
		t.Fatal("identical Products should compare equal")
	}
	second.Stock = 3
	if first == second {
		t.Fatal("Products with different Stock should not compare equal")
	}
}
