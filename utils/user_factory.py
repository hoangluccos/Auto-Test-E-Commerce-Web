"""Factory producing unique, valid user profiles for registration tests."""

from dataclasses import dataclass
from uuid import uuid4

from faker import Faker

fake = Faker()

#: Countries offered by the site's country dropdown.
SUPPORTED_COUNTRIES = (
    "India",
    "United States",
    "Canada",
    "Australia",
    "Israel",
    "New Zealand",
    "Singapore",
)


@dataclass(frozen=True)
class UserProfile:
    name: str
    email: str
    password: str
    title: str  # "Mr" | "Mrs"
    birth_day: str
    birth_month: str
    birth_year: str
    first_name: str
    last_name: str
    company: str
    address: str
    address2: str
    country: str
    state: str
    city: str
    zipcode: str
    mobile_number: str


def generate_user() -> UserProfile:
    """Build a user with a globally unique email so parallel runs never collide."""
    first_name = fake.first_name()
    last_name = fake.last_name()
    return UserProfile(
        name=f"{first_name} {last_name}",
        email=f"qa.{uuid4().hex[:12]}@example.com",
        password=fake.password(length=12),
        title="Mr",
        birth_day="15",
        birth_month="6",
        birth_year="1995",
        first_name=first_name,
        last_name=last_name,
        company=fake.company(),
        address=fake.street_address(),
        address2=fake.secondary_address(),
        country="Singapore",
        state=fake.state(),
        city=fake.city(),
        zipcode=fake.postcode(),
        mobile_number=fake.msisdn(),
    )
