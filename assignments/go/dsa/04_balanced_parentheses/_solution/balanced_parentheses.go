package main

func isBalanced(s string) bool {
	var stack []rune
	for _, ch := range s {
		if ch == '(' || ch == '[' || ch == '{' {
			stack = append(stack, ch)
		} else if ch == ')' || ch == ']' || ch == '}' {
			if len(stack) == 0 {
				return false
			}
			open := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			ok := (ch == ')' && open == '(') || (ch == ']' && open == '[') || (ch == '}' && open == '{')
			if !ok {
				return false
			}
		}
	}
	return len(stack) == 0
}
