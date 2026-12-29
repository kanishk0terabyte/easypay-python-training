"""my_utils package initializer."""

from .math_op import calculate_increment, calculate_percentage, calculate_average
from .text_op import clean_name, mask_email, word_count

__all__ = [
    "calculate_increment",
    "calculate_percentage",
    "calculate_average",
    "clean_name",
    "mask_email",
    "word_count",
]