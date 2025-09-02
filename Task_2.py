import collections

def is_palindrome(input_string):
    """
    Перевіряє, чи є рядок паліндромом, використовуючи двосторонню чергу.
    
    Args:
        input_string (str): Рядок, який потрібно перевірити.
        
    Returns:
        bool: True, якщо рядок є паліндромом, інакше - False.
    """
    # 1. Створення двосторонньої черги
    char_deque = collections.deque()
    
    # 2. Очищення рядка від пробілів та приведення до нижнього регістру
    for char in input_string:
        if 'a' <= char.lower() <= 'z' or 'а' <= char.lower() <= 'я':
            char_deque.append(char.lower())
    
    # 3. Порівняння символів з обох кінців черги
    is_palindrome_result = True
    while len(char_deque) > 1 and is_palindrome_result:
        first_char = char_deque.popleft()  # Видаляємо з лівого кінця
        last_char = char_deque.pop()       # Видаляємо з правого кінця
        
        if first_char != last_char:
            is_palindrome_result = False
            
    return is_palindrome_result

# Приклади використання
print(f"'A man a plan a canal Panama': {is_palindrome('A man a plan a canal Panama')}")
print(f"'Racecar': {is_palindrome('Racecar')}")
print(f"'Hello World': {is_palindrome('Hello World')}")
print(f"'Я несу гусеня': {is_palindrome('Я несу гусеня')}")
print(f"'Привіт світ': {is_palindrome('Привіт світ')}")