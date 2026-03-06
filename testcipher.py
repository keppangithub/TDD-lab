import unittest
from cipher import cipher as cipher
import pytest


c= cipher()

class PalindromeTest(unittest.TestCase):
    def testCasing(self):
        self.assertEqual(c.test_casing("Python"),"ythonP")
        self.assertEqual(c.test_casing("python"),"python")

    def testSpecialCharacter(self):
        self.assertEqual(c.check_specialCase("!@#"),"!@#")
        self.assertIsNone(c.check_specialCase("abc"))

    def testAlphabet(self):
        self.assertTrue(c.check_number("123"))
        self.assertFalse(c.check_number("abc"))
        
    def testEmptiness(self):
        self.assertEqual(c.checkEmptiness(None), None)
        self.assertEqual(c.checkEmptiness(""), "")
        self.assertEqual(c.checkEmptiness("hello"), "hello")

    def testPalindrome(self):
        self.assertTrue(c.is_palindrome("noon"))

    def testLetterTest(self):
        self.assertEqual(c.reverse("hello"), "olleh")

    def testUniqueLetter(self):
        self.assertEqual(c.testUniqueLetter("cat"), "act")

    def testPriority(self):
        self.assertEqual("noon", "noon")
        

def main():
    unittest.main()
if __name__ == '__main__':
    unittest.main()


