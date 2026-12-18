import os
import sys

import moduletest as mt

try:
    from ..sample_output.modtest import divide
except ImportError:
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from sample_output.modtest import divide

print(mt.add(5, 2))
print(mt.sub(5, 2))
print(mt.multiply(5, 2))
print("")

print(divide(5, 2))
