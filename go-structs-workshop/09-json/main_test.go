package main

import (
	"encoding/json"
	"strings"
	"testing"
)

func TestProductJSON(t *testing.T) {
	product := Product{Name: "Coffee", Price: 450, Stock: 10, internalNote: "warehouse only"}
	data, err := json.Marshal(product)
	if err != nil {
		t.Fatal(err)
	}
	got := string(data)
	want := `{"name":"Coffee","price":450,"stock":10}`
	if got != want {
		t.Fatalf("JSON = %s, want %s", got, want)
	}
	if strings.Contains(got, "internalNote") || strings.Contains(got, "warehouse only") {
		t.Fatalf("unexported field leaked into JSON: %s", got)
	}
}
