# Lists and Dictionaries Exercises

## Exercise 1: Inventory Management
Create a program that manages an inventory using a dictionary:
- Add new items with quantities
- Update quantities
- Remove items
- Display all items
- Search for specific items
- Display low-stock items (quantity < 5)

---

## Exercise 2: Character Frequency Counter
Write a function that takes a string and returns a dictionary showing how many times each character appears.

**Example:**
```python
count_characters("hello world")
# Returns: {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
```

---

## Exercise 3: Contact Book
Create a contact book program with these features:
- Add contacts (name, phone, email)
- Search contacts by name
- Update contact information
- Delete contacts
- Display all contacts in alphabetical order
- Export contacts to a formatted list

---

## Exercise 4: List Manipulation
Write functions to:
- Remove duplicates from a list (preserve order)
- Find common elements between two lists
- Find elements in list A but not in list B
- Merge two dictionaries (second overwrites first for duplicate keys)
- Flatten a nested list

---

## Exercise 5: Student Grade Book
Create a grade book system using dictionaries:

```python
gradebook = {
    'Alice': [85, 92, 88, 95],
    'Bob': [70, 85, 80, 78],
    'Charlie': [95, 98, 92, 100]
}
```

Write functions to:
- Add a new student
- Add a grade for a student
- Calculate each student's average
- Find the class average
- Identify the top performer
- List students failing (average < 70)

---

## Exercise 6: Word Frequency Analysis
Write a function that:
- Takes a long text string
- Splits it into words
- Counts word frequency (case-insensitive)
- Returns the top 10 most common words
- Ignores common words like "the", "a", "an", "and", "or", etc.

---

## Exercise 7: Nested Data Structures
Create a program that manages a library using nested dictionaries:

```python
library = {
    'Fiction': {
        'Book Title 1': {'author': 'Author 1', 'available': True, 'isbn': '123'},
        'Book Title 2': {'author': 'Author 2', 'available': False, 'isbn': '456'}
    },
    'Non-Fiction': {
        # ...
    }
}
```

Features:
- Add books to categories
- Check out books (set available to False)
- Return books (set available to True)
- Search by title or author
- Display all available books
- List books by category



