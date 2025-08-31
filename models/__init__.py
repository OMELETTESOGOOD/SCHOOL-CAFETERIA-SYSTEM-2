# This file makes the models directory a package.
# You can also optionally import model classes here for easier access.

from .user import User
from .menu import Menu
from .order import Order
from .inventory import Inventory

__all__ = ["User", "Menu", "Order", "Inventory"]
