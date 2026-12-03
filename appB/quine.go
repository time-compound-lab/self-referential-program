package main

import "fmt"

func main() {
	fmt.Printf("%s%c%s%c%c", q, 96, q, 96, 10)
}

var q = `package main

import "fmt"

func main() {
	fmt.Printf("%s%c%s%c%c", q, 96, q, 96, 10)
}

var q = `
