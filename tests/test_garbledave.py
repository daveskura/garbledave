"""Unit tests for GarbleDave."""

import unittest

from garbledave_package import GarbleDave, garbledave


class TestGarbleDave(unittest.TestCase):

	def setUp(self):
		self.cipher = garbledave()

	def test_lowercase_rotation(self):
		self.assertEqual(self.cipher.garbleit("abcxyz"), "bcdyza")

	def test_uppercase_rotation(self):
		self.assertEqual(self.cipher.garbleit("ABCXYZ"), "BCDYZA")

	def test_digit_rotation(self):
		self.assertEqual(self.cipher.garbleit("012789"), "123890")

	def test_mixed_string(self):
		self.assertEqual(self.cipher.garbleit("Hello123"), "Ifmmp234")

	def test_punctuation_and_whitespace(self):
		self.assertEqual(self.cipher.garbleit("Hello, World!\n"), "Ifmmp, Xpsme!\n")

	def test_empty_string(self):
		self.assertEqual(self.cipher.garbleit(""), "")

	def test_unicode_is_preserved(self):
		original = "café naïve 😀"
		self.assertEqual(self.cipher.garbleit(original), "dbgé obïwf 😀")

	def test_reverse_rotation(self):
		self.assertEqual(self.cipher.ungarbleit("bcdyza"), "abcxyz")

	def test_round_trip(self):
		original = "Hello World! 123 @#$ café 😀"
		self.assertEqual(self.cipher.ungarbleit(self.cipher.garbleit(original)), original)

	def test_all_ascii_characters_round_trip(self):
		original = "".join(chr(value) for value in range(128))
		self.assertEqual(self.cipher.ungarbleit(self.cipher.garbleit(original)), original)

	def test_original_class_name_and_alias(self):
		self.assertEqual(garbledave().garbleit("abc"), "bcd")
		self.assertEqual(GarbleDave().garbleit("abc"), "bcd")

	def test_original_instance_method_interface(self):
		self.assertEqual(self.cipher.garbleit("abc"), "bcd")
		self.assertEqual(self.cipher.ungarbleit("bcd"), "abc")

	def test_non_strings_raise_type_error(self):
		for value in (None, 123, 12.5, [], {}):
			with self.subTest(value=value):
				with self.assertRaises(TypeError):
					self.cipher.garbleit(value)
				with self.assertRaises(TypeError):
					self.cipher.ungarbleit(value)


if __name__ == "__main__":
	unittest.main()
