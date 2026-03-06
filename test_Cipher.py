import unittest
from cipher import Cipher

c = Cipher()

"""
Equivalence Partitioning Table
=======================================================================
EC   | Class Description                          | Input    | Expected
-----|---------------------------------------------|----------|----------
EC1  | None input                                  | None     | None
EC2  | Empty string                                | ""       | ""
EC3  | Numeric string (non-alpha)                  | "123"    | "123"
EC4  | Special characters (non-alpha)              | "!@#"    | "!@#"
EC5  | Mixed alphanum (non-alpha)                  | "abc1"   | "abc1"
EC6  | Single letter (palindrome by definition)    | "a"      | "a"
EC7  | Two-letter palindrome                       | "aa"     | "aa"
EC8  | Two-letter unique letters                   | "ab"     | "ba"
EC9  | Palindrome – odd length                     | "level"  | "level"
EC10 | Palindrome – even length                    | "deed"   | "deed"
EC11 | Conflict: palindrome beats repeated letters | "noon"   | "noon"
EC12 | Repeated letters, not palindrome            | "hello"  | "olleh"
EC13 | Repeated letters, not palindrome (longer)   | "aabb"   | "bbaa"
EC14 | All unique letters (lowercase)              | "cat"    | "atc"
EC15 | All unique letters (mixed case, preserved)  | "Python" | "ythonP"
EC16 | All unique letters (uppercase preserved)    | "CATS"   | "ATSC"
EC17 | Mixed case palindrome                       | "Level"  | "Level"
=======================================================================
"""


class TestCipherEncode(unittest.TestCase):

    # EC1 – None input
    def test_none_input(self):
        self.assertIsNone(c.encode(None))

    # EC2 – Empty string
    def test_empty_string(self):
        self.assertEqual(c.encode(""), "")

    # EC3 – Numeric string
    def test_numeric_string(self):
        self.assertEqual(c.encode("123"), "123")

    # EC4 – Special characters
    def test_special_characters(self):
        self.assertEqual(c.encode("!@#"), "!@#")

    # EC5 – Mixed alphanumeric (not purely alphabetic)
    def test_mixed_alphanum(self):
        self.assertEqual(c.encode("abc1"), "abc1")

    # EC6 – Single letter (palindrome by definition)
    def test_single_letter(self):
        self.assertEqual(c.encode("a"), "a")

    # EC7 – Two-letter palindrome
    def test_two_letter_palindrome(self):
        self.assertEqual(c.encode("aa"), "aa")

    # EC8 – Two-letter unique
    def test_two_letter_unique(self):
        self.assertEqual(c.encode("ab"), "ba")

    # EC9 – Palindrome odd length
    def test_palindrome_odd(self):
        self.assertEqual(c.encode("level"), "level")

    # EC10 – Palindrome even length
    def test_palindrome_even(self):
        self.assertEqual(c.encode("deed"), "deed")

    # EC11 – Conflict: palindrome beats repeated-letter rule
    def test_palindrome_beats_repeated(self):
        self.assertEqual(c.encode("noon"), "noon")

    # EC12 – Repeated letters, not palindrome (short)
    def test_repeated_not_palindrome_short(self):
        self.assertEqual(c.encode("hello"), "olleh")

    # EC13 – Repeated letters, not palindrome (longer)
    def test_repeated_not_palindrome_long(self):
        self.assertEqual(c.encode("aabb"), "bbaa")

    # EC14 – All unique letters lowercase
    def test_unique_letters_lowercase(self):
        self.assertEqual(c.encode("cat"), "atc")

    # EC15 – All unique letters mixed case (casing preserved)
    def test_unique_letters_mixed_case(self):
        self.assertEqual(c.encode("Python"), "ythonP")

    # EC16 – All unique letters uppercase preserved
    def test_unique_letters_uppercase(self):
        self.assertEqual(c.encode("CATS"), "ATSC")

    # EC17 – Mixed case palindrome
    def test_mixed_case_palindrome(self):
        self.assertEqual(c.encode("Level"), "Level")


if __name__ == "__main__":
    unittest.main()
