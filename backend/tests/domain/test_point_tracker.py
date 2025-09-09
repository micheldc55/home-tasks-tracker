from datetime import datetime

import pytest
from pytest import fixture

from domain.point_tracker import PointDeltaInstance


@fixture
def todays_date() -> datetime:
    return datetime.now()


@fixture
def point_delta_positive_instance(todays_date: datetime) -> PointDeltaInstance:
    return PointDeltaInstance(
        id="1",
        user_id="1",
        ref_task_instance_id="1",
        delta_points=10,
        created_at=todays_date,
    )


@fixture
def point_delta_negative_instance(todays_date: datetime) -> PointDeltaInstance:
    return PointDeltaInstance(
        id="1",
        user_id="1",
        ref_task_instance_id="1",
        delta_points=-10,
        created_at=todays_date,
    )


def test_point_delta_instance_valid(point_delta_positive_instance: PointDeltaInstance, todays_date: datetime):
    assert isinstance(point_delta_positive_instance, PointDeltaInstance)
    assert point_delta_positive_instance.id == "1"
    assert point_delta_positive_instance.user_id == "1"
    assert point_delta_positive_instance.ref_task_instance_id == "1"
    assert point_delta_positive_instance.delta_points == 10
    assert point_delta_positive_instance.created_at == todays_date


def test_point_delta_instance_negative_valid(point_delta_negative_instance: PointDeltaInstance, todays_date: datetime):
    assert isinstance(point_delta_negative_instance, PointDeltaInstance)
    assert point_delta_negative_instance.id == "1"
    assert point_delta_negative_instance.user_id == "1"
    assert point_delta_negative_instance.ref_task_instance_id == "1"
    assert point_delta_negative_instance.delta_points == -10
    assert point_delta_negative_instance.created_at == todays_date


def test_point_delta_instance_invalid_delta_points():
    with pytest.raises(ValueError):
        PointDeltaInstance(
            id="1",
            user_id="1",
            ref_task_instance_id="1",
            delta_points=1.5,
            created_at=datetime.now(),
        )