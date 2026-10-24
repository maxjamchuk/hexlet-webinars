package main

import (
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
)

var stages = []string{
	"00-variables",
	"01-first-struct",
	"02-zero-values",
	"03-copying",
	"04-pointers",
	"05-value-receiver",
	"06-pointer-receiver",
	"07-constructor",
	"08-collections",
	"09-json",
	"10-range-copy",
	"11-composition",
	"12-comparison",
}

func normalizeLineEndings(s string) string {
	return strings.ReplaceAll(s, "\r\n", "\n")
}

func main() {
	root, err := os.Getwd()
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}

	failed := false
	for _, stage := range stages {
		path := filepath.Join(root, "testdata", stage+".txt")
		expected, readErr := os.ReadFile(path)
		if readErr != nil {
			fmt.Printf("[FAIL] %s: read %s: %v\n", stage, path, readErr)
			failed = true
			continue
		}

		cmd := exec.Command("go", "run", "./"+stage)
		cmd.Dir = root
		stdout, runErr := cmd.Output()
		if runErr != nil || normalizeLineEndings(string(stdout)) != normalizeLineEndings(string(expected)) {
			fmt.Printf("[FAIL] %s\n", stage)
			if runErr != nil {
				fmt.Printf("  go run: %v\n", runErr)
				if exitErr, ok := runErr.(*exec.ExitError); ok && len(exitErr.Stderr) > 0 {
					fmt.Printf("  stderr: %s\n", exitErr.Stderr)
				}
			}
			fmt.Printf("  expected: %q\n", normalizeLineEndings(string(expected)))
			fmt.Printf("  actual:   %q\n", normalizeLineEndings(string(stdout)))
			failed = true
			continue
		}
		fmt.Printf("[PASS] %s\n", stage)
	}
	if failed {
		os.Exit(1)
	}
}
