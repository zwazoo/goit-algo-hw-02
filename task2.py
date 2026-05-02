# Перевірка на паліндром

from collections import deque

def is_palindrome(text: str) -> bool:
    print(f"Перевіряємо: '{text}'")

    cleaned_text = ''.join(char.lower() for char in text if char.isalnum())
    d = deque(cleaned_text)

    while len(d) > 1:
        if d.popleft() != d.pop():
            print("Не паліндром")
            return False
        
    print("Це паліндром")
    return True

is_palindrome("І розморозь зором зорі")
is_palindrome("Дорогу здолає той, хто йде")