# Regular Expressions Exercises

## Exercise 1: Phone Number Extractor
Write a regex pattern and function to extract phone numbers from text in various formats:
- (123) 456-7890
- 123-456-7890
- 123.456.7890
- 1234567890
- +1 (123) 456-7890

Return all phone numbers found in a text.

---

## Exercise 2: Email Extractor
Write a function that finds all email addresses in a text using regex:
- Standard format: user@domain.com
- With dots: first.last@company.co.uk
- With numbers: user123@mail99.com
- Validate domain extensions (.com, .org, .edu, etc.)

---

## Exercise 3: Password Strength Checker
Use regex to check password requirements:
- At least 8 characters: `r'.{8,}'`
- Contains uppercase: `r'[A-Z]'`
- Contains lowercase: `r'[a-z]'`
- Contains digit: `r'\d'`
- Contains special char: `r'[!@#$%^&*]'`

Return which requirements are met and which are missing.

---

## Exercise 4: Date Format Validator and Converter
Write functions to:
- Match dates in formats: MM/DD/YYYY, DD-MM-YYYY, YYYY.MM.DD
- Extract day, month, year components
- Convert between formats
- Validate reasonable date ranges

---

## Exercise 5: URL Parser
Create a function that uses regex to parse URLs and extract:
- Protocol (http, https, ftp)
- Domain name
- Port (if present)
- Path
- Query parameters
- Fragment/anchor

---

## Exercise 6: Credit Card Validator
Write a function that:
- Detects credit card numbers in text
- Identifies card type (Visa, MasterCard, Amex) by pattern
- Validates format using Luhn algorithm
- Optionally masks the number (shows only last 4 digits)

**Patterns:**
- Visa: starts with 4, 16 digits
- MasterCard: starts with 51-55, 16 digits
- Amex: starts with 34 or 37, 15 digits

---

## Exercise 7: Log Parser
Write a function that parses log file entries like:

```
2024-10-15 14:23:45 [ERROR] Connection timeout - server.py:42
2024-10-15 14:23:50 [INFO] Retrying connection - server.py:45
```

Extract:
- Date and time
- Log level (ERROR, INFO, WARNING, etc.)
- Message
- Source file and line number

---

## Exercise 8: HTML Tag Stripper
Write a function that:
- Removes all HTML tags from text
- Preserves the text content
- Handles nested tags
- Optionally keeps certain tags (like bold or italic)

---

## Exercise 9: IP Address Validator
Create a function that validates IPv4 addresses:
- Format: xxx.xxx.xxx.xxx
- Each octet between 0-255
- Reject invalid formats
- Also detect IP addresses in text

---

## Exercise 10: Text Redactor
Write a function that uses regex to redact sensitive information:
- Social Security Numbers (XXX-XX-XXXX)
- Credit card numbers
- Email addresses
- Phone numbers

Replace with appropriate masking (e.g., "***-**-6789" for SSN).



