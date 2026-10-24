package main

import (
	"encoding/json"
	"fmt"
	"log"
)

type Product struct {
	Name         string `json:"name"`
	Price        int    `json:"price"`
	Stock        int    `json:"stock"`
	internalNote string
}

func main() {
	product := Product{Name: "Coffee", Price: 450, Stock: 10, internalNote: "warehouse only"}
	data, err := json.Marshal(product)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(string(data))
}
