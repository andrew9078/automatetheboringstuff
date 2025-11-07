# String Manipulation Exercises

## Exercise 1: Text Formatter
Write functions to format text in various ways:
- `to_title_case(text)` - Capitalize First Letter Of Each Word
- `to_snake_case(text)` - convert_to_snake_case
- `to_camel_case(text)` - convertToCamelCase
- `to_kebab_case(text)` - convert-to-kebab-case

---

## Exercise 2: Phone Number Formatter
Write a function that formats phone numbers:
- Input: "1234567890" or "123-456-7890" or "(123) 456-7890"
- Output: "(123) 456-7890"
- Handle various input formats
- Validate that it's 10 digits

---

## Exercise 3: String Compression
Write a function that compresses strings using character counts:
- "aaabbcccc" → "a3b2c4"
- "abcd" → "abcd" (don't compress if result would be longer)
- Also write a decompression function

---

## Exercise 4: Email Validator
Write a function that validates email addresses:
- Must have one @ symbol
- Must have at least one dot after @
- Local part (before @) can contain letters, numbers, dots, underscores
- Domain must have valid format
- Return True/False and explanation

---

## Exercise 5: Pig Latin Translator
Write a function that converts English words to Pig Latin:
- Words starting with consonants: move consonants to end and add "ay" (hello → ellohay)
- Words starting with vowels: add "way" to the end (apple → appleway)
- Preserve capitalization patterns
- Handle full sentences

---

## Exercise 6: Table Printer
Write a function that displays data in a formatted table:

```python
data = [
    ['Name', 'Age', 'City'],
    ['Alice', '25', 'New York'],
    ['Bob', '30', 'San Francisco'],
    ['Charlie', '35', 'Los Angeles']
]
```

Output:
```
Name    | Age | City          
--------|-----|---------------
Alice   | 25  | New York      
Bob     | 30  | San Francisco 
Charlie | 35  | Los Angeles   
```

---

## Exercise 7: Text Justify
Write a function that justifies text to a specific width:
- Left justify
- Right justify
- Center justify
- Full justify (add spaces between words to reach exact width)

**Example:**
```python
text = "The quick brown fox"
width = 30

# Left: "The quick brown fox       "
# Right: "       The quick brown fox"
# Center: "   The quick brown fox    "
```

---

## Exercise 8: Acronym Generator
Write a function that creates acronyms from phrases:
- "Portable Network Graphics" → "PNG"
- "Self Contained Underwater Breathing Apparatus" → "SCUBA"
- Handle words to ignore like "the", "and", "of", etc.



