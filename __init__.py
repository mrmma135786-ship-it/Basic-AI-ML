"""
utils package
-------------
A small custom package grouping related helper modules, so they can be
imported either as:

    from utils import math_utils, string_utils

or individual names can be pulled straight out of a module:

    from utils.math_utils import factorial, Calculator
"""

from . import math_utils
from . import string_utils

__all__ = ["math_utils", "string_utils"]
