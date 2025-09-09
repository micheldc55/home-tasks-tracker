from datetime import datetime, timedelta

import pytest
from pytest import fixture

from domain.recurrence_rules import RecurrenceRule
from domain.recurrence_rules_enums import RecurrenceRuleFrequency


@fixture
def todays_date() -> datetime:
    return datetime.now()


@fixture
def recurrence_rule(todays_date: datetime) -> RecurrenceRule:
    return RecurrenceRule(
        id="1",
        kind=RecurrenceRuleFrequency.DAILY,
        description="Daily recurrence rule",
        created_at=todays_date,
        start_date=todays_date + timedelta(days=1),
        valid_until=todays_date + timedelta(days=7),
    )


def test_recurrence_rule_valid(recurrence_rule: RecurrenceRule, todays_date: datetime):
    assert isinstance(recurrence_rule, RecurrenceRule)
    assert recurrence_rule.id == "1"
    assert recurrence_rule.kind == RecurrenceRuleFrequency.DAILY
    assert recurrence_rule.description == "Daily recurrence rule"
    assert recurrence_rule.created_at == todays_date
    assert recurrence_rule.start_date == todays_date + timedelta(days=1)
    assert recurrence_rule.valid_until == todays_date + timedelta(days=7)
    

def test_invalid_start_end_dates(todays_date: datetime):
    with pytest.raises(ValueError):
        RecurrenceRule(
            id="1",
            kind=RecurrenceRuleFrequency.DAILY,
            description="Daily recurrence rule",
            created_at=todays_date,
            start_date=todays_date + timedelta(days=2),
            valid_until=todays_date + timedelta(days=1),
        )


def test_non_valid_recurrence_kind(todays_date: datetime):
    with pytest.raises(ValueError):
        RecurrenceRule(
            id="1",
            kind="invalid",
            description="Daily recurrence rule",
            created_at=todays_date,
            start_date=todays_date + timedelta(days=1),
            valid_until=todays_date + timedelta(days=7),
        )