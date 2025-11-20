from collections import deque


def magic_string_fn(user_str: str) -> bool:
    normalize_str = user_str.replace(" ", "").lower()
    new_queue = deque(normalize_str)

    while len(new_queue) > 1:
        right_symb = new_queue.pop()
        left_symb = new_queue.popleft()

        if left_symb != right_symb:
            print("Result: Not a palindrome (symbols do not match).")
            return False

    print("Result: It IS a palindrome (all pairs matched).")
    return True
