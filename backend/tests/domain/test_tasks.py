from datetime import datetime, timedelta

import pytest
from pytest import fixture

from domain.tasks import Task, TaskInstance
from domain.recurrence_rules import RecurrenceRule

@fixture
def todays_date() -> datetime:
    return datetime.now()

@fixture
def task_active_non_completed_no_recurrence_no_spawn(todays_date: datetime) -> Task:
    return Task(
        id="1",
        title="Clean sink",
        description="Clean the kitchen sink above the dishwasher",
        points=10,
        created_at=todays_date,
        last_updated_at=todays_date,
        is_active=True,
        is_completed=False,
        recurrence=None,
        spawns=None,
    )

@fixture
def task_completed_no_recurrence_no_spawn(todays_date: datetime) -> Task:
    return Task(
        id="1",
        title="Clean sink",
        description="Clean the kitchen sink above the dishwasher",
        points=10,
        created_at=todays_date,
        last_updated_at=todays_date,
        is_active=False,
        is_completed=True,
        recurrence=None,
        spawns=None,
    )


@fixture
def task_with_recurrence_no_spawn(todays_date: datetime) -> Task:
    return Task(
        id="1",
        title="Clean sink",
        description="Clean the kitchen sink above the dishwasher",
        points=10,
        created_at=todays_date,
        last_updated_at=todays_date,
        is_active=False,
        is_completed=True,
        recurrence=RecurrenceRule.daily(
            id="1",
            description="Daily recurrence rule",
            created_at=todays_date,
            start_date=todays_date + timedelta(days=1),
            valid_until=todays_date + timedelta(days=7),
        ),
        spawns=None,
    )


@fixture
def task_with_recurrence_with_spawn(
        todays_date: datetime, 
        task_active_non_completed_no_recurrence_no_spawn: Task, 
        task_completed_no_recurrence_no_spawn: Task
    ) -> Task:
    task_instance_1 = task_active_non_completed_no_recurrence_no_spawn.create_instance(assignee_id="1", created_date=todays_date)
    task_instance_2 = task_completed_no_recurrence_no_spawn.create_instance(assignee_id="1", created_date=todays_date)
    
    return Task(
        id="1",
        title="Clean sink",
        description="Clean the kitchen sink above the dishwasher",
        points=10,
        created_at=todays_date,
        last_updated_at=todays_date,
        is_active=False,
        is_completed=True,
        recurrence=RecurrenceRule.daily(
            id="1",
            description="Daily recurrence rule",
            created_at=todays_date,
            start_date=todays_date + timedelta(days=1),
            valid_until=todays_date + timedelta(days=7),
        ),
        spawns=[task_instance_1, task_instance_2],
    )


def test_task_active_non_completed_no_recurrence_no_spawn(todays_date: datetime, task_active_non_completed_no_recurrence_no_spawn: Task):
    assert isinstance(task_active_non_completed_no_recurrence_no_spawn, Task)
    assert task_active_non_completed_no_recurrence_no_spawn.id == "1"
    assert task_active_non_completed_no_recurrence_no_spawn.title == "Clean sink"
    assert task_active_non_completed_no_recurrence_no_spawn.description == "Clean the kitchen sink above the dishwasher"
    assert task_active_non_completed_no_recurrence_no_spawn.points == 10
    assert task_active_non_completed_no_recurrence_no_spawn.created_at == todays_date
    assert task_active_non_completed_no_recurrence_no_spawn.last_updated_at == todays_date
    assert task_active_non_completed_no_recurrence_no_spawn.is_active == True
    assert task_active_non_completed_no_recurrence_no_spawn.is_completed == False
    assert task_active_non_completed_no_recurrence_no_spawn.recurrence is None
    assert task_active_non_completed_no_recurrence_no_spawn.spawns is None


def test_task_completed_no_recurrence_no_spawn(todays_date: datetime, task_completed_no_recurrence_no_spawn: Task):
    assert isinstance(task_completed_no_recurrence_no_spawn, Task)
    assert task_completed_no_recurrence_no_spawn.id == "1"
    assert task_completed_no_recurrence_no_spawn.title == "Clean sink"
    assert task_completed_no_recurrence_no_spawn.description == "Clean the kitchen sink above the dishwasher"
    assert task_completed_no_recurrence_no_spawn.points == 10
    assert task_completed_no_recurrence_no_spawn.created_at == todays_date
    assert task_completed_no_recurrence_no_spawn.last_updated_at == todays_date
    assert task_completed_no_recurrence_no_spawn.is_active == False
    assert task_completed_no_recurrence_no_spawn.is_completed == True
    assert task_completed_no_recurrence_no_spawn.recurrence is None
    assert task_completed_no_recurrence_no_spawn.spawns is None


def test_task_with_recurrence_no_spawn(todays_date: datetime, task_with_recurrence_no_spawn: Task):
    assert isinstance(task_with_recurrence_no_spawn, Task)
    assert task_with_recurrence_no_spawn.id == "1"
    assert task_with_recurrence_no_spawn.title == "Clean sink"
    assert task_with_recurrence_no_spawn.description == "Clean the kitchen sink above the dishwasher"
    assert task_with_recurrence_no_spawn.points == 10
    assert task_with_recurrence_no_spawn.created_at == todays_date
    assert task_with_recurrence_no_spawn.last_updated_at == todays_date
    assert task_with_recurrence_no_spawn.is_active == False
    assert task_with_recurrence_no_spawn.is_completed == True
    assert isinstance(task_with_recurrence_no_spawn.recurrence, RecurrenceRule)
    assert task_with_recurrence_no_spawn.spawns is None


def test_task_with_recurrence_with_spawn(todays_date: datetime, task_with_recurrence_with_spawn: Task):
    assert isinstance(task_with_recurrence_with_spawn, Task)
    assert task_with_recurrence_with_spawn.id == "1"
    assert task_with_recurrence_with_spawn.title == "Clean sink"
    assert task_with_recurrence_with_spawn.description == "Clean the kitchen sink above the dishwasher"
    assert task_with_recurrence_with_spawn.points == 10
    assert task_with_recurrence_with_spawn.created_at == todays_date
    assert task_with_recurrence_with_spawn.last_updated_at == todays_date
    assert task_with_recurrence_with_spawn.is_active == False
    assert task_with_recurrence_with_spawn.is_completed == True
    assert isinstance(task_with_recurrence_with_spawn.recurrence, RecurrenceRule)
    assert isinstance(task_with_recurrence_with_spawn.spawns, list)
    
    for spawn in task_with_recurrence_with_spawn.spawns:
        assert isinstance(spawn, TaskInstance)


def test_task_create_instance(todays_date: datetime, task_active_non_completed_no_recurrence_no_spawn: Task):
    task_instance = task_active_non_completed_no_recurrence_no_spawn.create_instance(assignee_id="1", created_date=todays_date)

    assert isinstance(task_instance, TaskInstance)
    assert task_instance.status == "pending"