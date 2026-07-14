import random
import string
from datetime import date, timedelta
from time import time

def generate_birthdate_for_age(age: int, extra_days: int = 0) -> str:
    """
    Calculates a birthdate for a given age.
    Optionally adds extra days to support boundary value tests.
    Returns a date string in the format DD-MM-YYYY.
    """
    today = date.today()
    birthdate = today.replace(year=today.year - age) - timedelta(days=extra_days)
    return birthdate.strftime("%d-%m-%Y")


def generate_current_date_for_birthdate() -> str:
    """
    Returns today's date in the format DD-MM-YYYY.
    """
    return date.today().strftime("%d-%m-%Y")


def generate_user_email_for_login(base_username: str, base_email: str) -> str:
    """
    Creates a unique email address for automated MarketMate login tests.

    A timestamp is appended to the username to avoid duplicate
    registrations during repeated test execution.
    """
    return f"{base_username}{int(time())}{base_email}"


def generate_randomized_full_name(fullname: str) -> str:
    """
    Creates a unique full name for automated MarketMate tests.
    A random suffix is appended to the provided name to avoid duplicate
    customer registrations.
    """
    return f"{fullname}{"".join(random.choices(string.ascii_letters, k=6))}"

