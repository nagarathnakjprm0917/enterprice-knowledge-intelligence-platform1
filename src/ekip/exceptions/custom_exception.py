import sys


class EKIPException(Exception):
    """
    Base exception class for the EKIP project.
    """

    def __init__(self, error_message: str):
        super().__init__(error_message)
        self.error_message = error_message

    def __str__(self):
        return self.error_message