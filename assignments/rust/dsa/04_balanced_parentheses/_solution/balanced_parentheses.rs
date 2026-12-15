pub fn is_balanced(s: &str) -> bool {
    let mut stack: Vec<char> = Vec::new();
    for ch in s.chars() {
        match ch {
            '(' | '[' | '{' => stack.push(ch),
            ')' | ']' | '}' => {
                let open = match stack.pop() {
                    Some(c) => c,
                    None => return false,
                };
                let ok = (ch == ')' && open == '(')
                    || (ch == ']' && open == '[')
                    || (ch == '}' && open == '{');
                if !ok {
                    return false;
                }
            }
            _ => {}
        }
    }
    stack.is_empty()
}
