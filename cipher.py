import re


class cipher:
    def is_palindrome(self, s):
        s = re.sub(r'[^a-zA-Z0-9]', '', s.lower())  # Remove non-alphanumeric characters and convert to lowercase
        return s == s[::-1]

    def test_casing(self, s):
        if s and s[0].isupper():
            return s[1:] + s[0]  # Rotate left by one
        return s

    def check_number(self, text):
        return text.isdigit() 

    def checkEmptiness(self, text):
        if text is None:
            return None
        elif text == "":
            return ""
        else:
            return text

    def check_specialCase(self, text):
        if re.search(r'[^a-zA-Z0-9]', text):
            return text
        else:
            return None

    def testUniqueLetter(self, text):
        unique_letters = set(text)
        return ''.join(sorted(unique_letters)) # Sort the unique letters and join them into a string to return

    def reverse(self, text):
        return text[::-1] # Reverse the string by slicing it with a step of -1


class Cipher:
    def encode(self, word):
        # None and empty string returned unchanged
        if word is None:
            return None
        if word == "":
            return ""

        # Non-alphabetic input (numbers, special chars) returned unchanged
        if not word.isalpha(): 
            return word

        lower = word.lower() # Convert the word to lowercase for uniformity in checks

        # Rule 1 - Palindrome (highest priority): leave unchanged
        if lower == lower[::-1]: # Check if the word is a palindrome by comparing it to its reverse
            return word

        # Rule 2 - Repeated Letter (medium priority): reverse the word
        if len(set(lower)) < len(lower): # Check if there are repeated letters by comparing the length of the set of characters to the length of the word
            return word[::-1]

        # Rule 3 - Unique Letter (lowest priority): rotate left by one
        return word[1:] + word[0] # Rotate the word left by one by taking the substring from index 1 to the end and appending the first character at the end
