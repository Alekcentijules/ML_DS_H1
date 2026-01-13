"""
Assistant Bot — Address Book Package

The module implements a console assistant bot for managing contacts:
- adding/changing/deleting contacts
- storing phone numbers and birthdays
- searching for upcoming birthdays (with transfer to Monday)
"""

from address_book.book_tools import Record, AddressBook
from address_book.command_parser import parse_input
from address_book.handler_functions import COMMANDS
from address_book.utils import input_error