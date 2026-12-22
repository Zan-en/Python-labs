import unittest

from laba_4.tasks import compress_string, count_vowels, find_common_elements, is_prime


class TestLab4Unittest(unittest.TestCase):
    def test_count_vowels(self):
        self.assertEqual(count_vowels(""), 0)
        self.assertEqual(count_vowels("rhythm, 123!"), 0)
        self.assertEqual(count_vowels("Hello, World!"), 3)
        self.assertEqual(count_vowels("Привет, МИР! 2026"), 3)

    def test_find_common_elements(self):
        self.assertEqual(find_common_elements([1, 2, 2, 3, 4], [2, 4, 4, 5]), [2, 4])
        self.assertEqual(find_common_elements([1, 2], [3, 4]), [])
        self.assertEqual(find_common_elements([], [1, 2]), [])
        self.assertEqual(find_common_elements(["b", "a", "b", "c"], ["c", "b", "b"]), ["b", "c"])

    def test_is_prime(self):
        for value in (-7, -1, 0, 1):
            self.assertFalse(is_prime(value))
        for value in (4, 6, 9, 15, 100):
            self.assertFalse(is_prime(value))
        for value in (2, 3, 5, 7, 101, 104729):
            self.assertTrue(is_prime(value))

    def test_compress_string(self):
        self.assertEqual(compress_string("aabcccccaaa"), "a2b1c5a3")
        self.assertEqual(compress_string("abcdef"), "abcdef")
        self.assertEqual(compress_string("x"), "x")
        self.assertEqual(compress_string(""), "")


if __name__ == "__main__":
    unittest.main()