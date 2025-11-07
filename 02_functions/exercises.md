# Functions Exercises

## Exercise 1: Palindrome Checker
Write a function `is_palindrome(text)` that returns True if the text is a palindrome (reads the same forwards and backwards), ignoring spaces, punctuation, and capitalization.

**Examples:**
- "racecar" → True
- "A man a plan a canal Panama" → True
- "hello" → False

---

## Exercise 2: Password Validator
Create a function `is_strong_password(password)` that returns True if a password meets these criteria:
- At least 8 characters long
- Contains at least one uppercase letter
- Contains at least one lowercase letter
- Contains at least one digit
- Contains at least one special character (!@#$%^&*)

---

## Exercise 3: List Statistics
Write a function `calculate_stats(numbers)` that takes a list of numbers and returns a dictionary containing:
- mean (average)
- median (middle value)
- mode (most common value)
- range (max - min)
- standard deviation (optional challenge)

---

## Exercise 4: Sentence Formatter
Write a function `format_sentence(text)` that:
- Capitalizes the first letter
- Ensures proper spacing (no double spaces)
- Adds a period at the end if there isn't punctuation
- Returns the formatted sentence

---

## Exercise 5: Prime Number Generator
Write a function `get_primes(n)` that returns a list of all prime numbers up to and including n.

Then write a function `is_prime(num)` that checks if a single number is prime.

---

## Exercise 6: Shopping Cart
Create functions to manage a shopping cart:

```python
def add_item(cart, item, price, quantity=1):
    """Add an item to the cart"""
    pass

def remove_item(cart, item):
    """Remove an item from the cart"""
    pass

def calculate_total(cart):
    """Calculate the total price"""
    pass

def display_cart(cart):
    """Display the cart contents"""
    pass
```

---

## Exercise 7: Text Analysis
Write a function `analyze_text(text)` that returns a dictionary with:
- Total number of characters
- Number of letters
- Number of digits
- Number of spaces
- Number of words
- Number of sentences
- Average word length
- Most common word (and its frequency)


