from datetime import datetime, timedelta

import pytest
from pytest import fixture

from domain.event_exceptions import EventException
from domain.event_exceptions_enums import EventExceptionType


@fixture
def todays_date() -> datetime:
    return datetime.now()


@fixture
def event_exception(todays_date: datetime) -> EventException:    
    return EventException(
        id="1",
        user_id="1",
        exception_type=EventExceptionType.VACATION,
        start_date=todays_date,
        end_date=todays_date + timedelta(days=7),
        created_at=todays_date,
        updated_at=todays_date,
    )


def test_event_exception_valid(event_exception: EventException, todays_date: datetime):
    assert isinstance(event_exception, EventException)
    assert event_exception.id == "1"
    assert event_exception.user_id == "1"
    assert event_exception.exception_type == EventExceptionType.VACATION
    assert event_exception.start_date == todays_date
    assert event_exception.end_date == todays_date + timedelta(days=7)
    assert event_exception.created_at == todays_date
    assert event_exception.updated_at == todays_date


def test_invalid_start_end_dates():
    with pytest.raises(ValueError):
        EventException(
            id="1",
            user_id="1",
            exception_type=EventExceptionType.VACATION,
            start_date=datetime.now() + timedelta(days=1),
            end_date=datetime.now(),
        )