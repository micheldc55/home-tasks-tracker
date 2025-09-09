from datetime import datetime, timedelta

import pytest
from pytest import fixture

from domain.users import User


@fixture
def todays_date() -> datetime:
    return datetime.now()


@fixture
def user(todays_date: datetime) -> User:
    return User(
        id="1",
        name="John Doe",
        email="john.doe@example.com",
        created_at=todays_date,
        updated_at=todays_date,
    )


def test_user_valid(user: User, todays_date: datetime):
    assert isinstance(user, User)
    assert user.id == "1"
    assert user.name == "John Doe"
    assert user.email == "john.doe@example.com"
    assert user.created_at == todays_date
    assert user.updated_at == todays_date


def test_user_raises_error_for_dates(todays_date: datetime):
    with pytest.raises(ValueError):
        User(
            id="1",
            name="John Doe",
            email="john.doe@example.com",
            created_at=todays_date + timedelta(days=1),
            updated_at=todays_date,
        )