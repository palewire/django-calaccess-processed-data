import datetime as dt
import warnings
from types import SimpleNamespace

from calaccess_processed_elections.merge import compute_diff


class FakeMeta:
    """Stands in for a Django model's _meta."""

    def __init__(self, names):
        self.names = names

    def get_fields(self):
        return [SimpleNamespace(name=n, is_relation=False) for n in self.names]


class FakeRecord:
    """A small object with the attributes compute_diff reads."""

    def __init__(self, **values):
        self._meta = FakeMeta([k for k in values if k not in OBJECT_FIELDS])
        self.created_at = dt.datetime(2020, 1, 1, tzinfo=dt.timezone.utc)
        self.updated_at = dt.datetime(2020, 1, 2, tzinfo=dt.timezone.utc)
        self.locked_fields = []
        self.__dict__.update(values)


OBJECT_FIELDS = ("created_at", "updated_at", "locked_fields")


def by_field(rows):
    return {row["field"]: row for row in rows}


def test_two_empty_but_different_values_do_not_crash():
    """Two different empty values (an empty string and None) used to raise an error."""
    rows = by_field(compute_diff(FakeRecord(note=""), FakeRecord(note=None)))
    assert rows["note"]["diff"] == "none"
    assert rows["note"]["new"] == ""


def test_empty_values_do_not_borrow_the_previous_field():
    """A pair of empty values must not pick up the previous field's result."""
    one = FakeRecord(name="Ada", note="")
    two = FakeRecord(name="", note=None)
    rows = by_field(compute_diff(one, two))
    assert rows["name"]["new"] == "Ada"
    assert rows["note"]["new"] == ""
    assert rows["note"]["diff"] == "none"


def test_updated_at_is_a_naive_utc_time_without_deprecation_warning():
    """The new updated_at is still a naive UTC time, and utcnow() is not used."""
    with warnings.catch_warnings():
        warnings.simplefilter("error", DeprecationWarning)
        rows = by_field(compute_diff(FakeRecord(name="a"), FakeRecord(name="b")))
    stamp = rows["updated_at"]["new"]
    assert stamp.tzinfo is None
    now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
    assert abs((now - stamp).total_seconds()) < 60


def test_locked_fields_row_reports_both_locked_field_lists():
    """The "two" value of the locked_fields row is obj2's locked fields."""
    one = FakeRecord(name="a")
    two = FakeRecord(name="b")
    one.locked_fields = ["x"]
    two.locked_fields = ["y"]
    rows = by_field(compute_diff(one, two))
    assert rows["locked_fields"]["one"] == ["x"]
    assert rows["locked_fields"]["two"] == ["y"]
