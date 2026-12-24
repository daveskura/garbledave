"""
GarbleDave
----------

A lightweight, reversible character-rotation utility.

Lowercase letters, uppercase letters, and digits rotate independently.
All other characters are preserved. This is obfuscation, not encryption.

Author: Dave Skura
"""

_LOWER = "abcdefghijklmnopqrstuvwxyz"
_UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
_DIGITS = "0123456789"
_SOURCE = _LOWER + _UPPER + _DIGITS

_FORWARD = str.maketrans(
	_SOURCE,
	_LOWER[1:] + _LOWER[0] +
	_UPPER[1:] + _UPPER[0] +
	_DIGITS[1:] + _DIGITS[0]
)

_REVERSE = str.maketrans(
	_SOURCE,
	_LOWER[-1] + _LOWER[:-1] +
	_UPPER[-1] + _UPPER[:-1] +
	_DIGITS[-1] + _DIGITS[:-1]
)


class garbledave:
	"""Apply and reverse GarbleDave's character rotation."""

	@staticmethod
	def garbleit(prm: str) -> str:
		"""Rotate ASCII letters and digits forward by one position."""
		if not isinstance(prm, str):
			raise TypeError("garbleit() requires a string")
		return prm.translate(_FORWARD)

	@staticmethod
	def ungarbleit(prm: str) -> str:
		"""Reverse a GarbleDave character rotation."""
		if not isinstance(prm, str):
			raise TypeError("ungarbleit() requires a string")
		return prm.translate(_REVERSE)


# Modern spelling retained alongside the original public class name.
GarbleDave = garbledave


if __name__ == "__main__":
	_cipher = garbledave()
	_original = input("Any string: ")
	_garbled = _cipher.garbleit(_original)

	print("Garbled: ", _garbled)
	print("Original:", _cipher.ungarbleit(_garbled))
