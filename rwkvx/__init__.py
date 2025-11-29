"""This is the main package for the rwkvx project.

It includes the primary modules and functions for the project.
"""

from .__about__ import (
    __version__,
)
from .conversation import (
    Message,
)

__all__ = ['Message', '__version__']
