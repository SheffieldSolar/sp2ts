"""
Unit tests for the sp2ts library.

.. code:: console

    $ python tests\test_sp2ts.py

Jamie Taylor 2020-03-31
"""

from datetime import UTC, date, datetime
from zoneinfo import ZoneInfo

import pytest
from data import TEST_ERROR_VALUES_FOR_SP2TS, TEST_ERROR_VALUES_FOR_TS2SP, TEST_VALUES

from sp2ts import dt2sp, from_unixtime, sp2dt, sp2ts, to_unixtime, ts2sp


def test_to_unixtime():
    """
    Test the `to_unixtime()` function with several test cases generated using
    http://www.epochconverter.com/

    Test datetimes:
        2020-03-28 12:34:56 (GMT) -> 2020-03-28T12:34:56Z -> 1585398896
        2020-03-29 12:34:56 (BST) -> 2020-03-29T11:34:56Z -> 1585481696
    """
    dt_no_dst_naive = datetime(2020, 3, 28, 12, 34, 56, tzinfo=None)
    dt_no_dst_aware = dt_no_dst_naive.replace(tzinfo=ZoneInfo("Europe/London"))
    dt_dst_naive = datetime(2020, 3, 29, 12, 34, 56, tzinfo=None)
    dt_dst_aware = dt_dst_naive.replace(tzinfo=ZoneInfo("Europe/London"))
    # Test with tz_info in the datetime object  (i.e. tz-aware datetime)
    assert to_unixtime(dt_no_dst_aware) == 1585398896
    assert to_unixtime(dt_dst_aware) == 1585481696
    # Test with separate tz_info
    assert to_unixtime(dt_no_dst_naive, "Europe/London") == 1585398896
    assert to_unixtime(dt_dst_naive, "Europe/London") == 1585481696
    # Test validations
    with pytest.raises(ValueError):
        to_unixtime(dt_no_dst_naive)
    with pytest.raises(ValueError):
        to_unixtime(dt_dst_naive)


def test_from_unixtime():
    """
    Test the `from_unixtime()` function with several test cases generated using
    http://www.epochconverter.com/

    Test datetimes:
        2020-03-28 12:34:56 (GMT) <-> 2020-03-28T12:34:56Z <-> 1585398896
        2020-03-29 12:34:56 (BST) <-> 2020-03-29T11:34:56Z <-> 1585481696
    """
    d1 = datetime(2020, 3, 28, 12, 34, 56, tzinfo=None)
    d2 = datetime(2020, 3, 29, 12, 34, 56, tzinfo=None)
    dt_no_dst_aware = d1.replace(tzinfo=ZoneInfo("Europe/London"))
    dt_no_dst_aware_utc = datetime(2020, 3, 28, 12, 34, 56, tzinfo=UTC)
    dt_dst_aware = d2.replace(tzinfo=ZoneInfo("Europe/London"))
    dt_dst_aware_utc = datetime(2020, 3, 29, 11, 34, 56, tzinfo=UTC)
    # Test with no tz_info in datetime object and no tz_info passed
    assert from_unixtime(1585398896) == dt_no_dst_aware_utc
    assert from_unixtime(1585481696) == dt_dst_aware_utc
    # Test with no tz_info in datetime object and tz_info passed
    assert from_unixtime(1585398896, "Europe/London") == dt_no_dst_aware
    assert from_unixtime(1585481696, "Europe/London") == dt_dst_aware
    assert from_unixtime(1585398896, "UTC") == dt_no_dst_aware_utc
    assert from_unixtime(1585481696, "UTC") == dt_dst_aware_utc


@pytest.mark.parametrize("testval", TEST_VALUES)
def test_sp2ts(testval):
    """
    Test the `sp2ts()` function.

    See circulars from Elexon in the Docs directory for settlement period convention on days
    where GB transitions from GMT to BST and vice versa.
    """
    assert sp2ts(testval["sp"][0], testval["sp"][1]) == testval["ts"]


@pytest.mark.parametrize("testval", TEST_ERROR_VALUES_FOR_SP2TS)
def test_sp2ts_errors(testval):
    """
    Test the `sp2ts()` function.

    Test raise error on bad date or SP (especially long-day/short-day during clock change).
    """
    with pytest.raises(testval["error"]):
        sp2ts(date_=testval["sp"][0], sp_=testval["sp"][1])


@pytest.mark.parametrize("testval", TEST_VALUES)
def test_ts2sp(testval):
    """
    Test the `ts2sp()` function.

    See circulars from Elexon in the Docs directory for settlement period convention on days
    where GB transitions from GMT to BST and vice versa.
    """
    assert ts2sp(testval["ts"]) == testval["sp"]


@pytest.mark.parametrize("testval", TEST_ERROR_VALUES_FOR_TS2SP)
def test_ts2sp_errors(testval):
    """
    Test the `ts2sp()` function errors.

    Test raise error when timestamp is wrong type or doesn't exist or isn't a 30 min interval.
    """
    with pytest.raises(testval["error"]):
        ts2sp(testval["ts"])


@pytest.mark.parametrize(
    ("utc_ts", "expected_wall", "expected_sp"),
    [
        # Spring 2026-03-29: 00:59:59 GMT -> 02:00:00 BST
        (1774745999, datetime(2026, 3, 29, 0, 59, 59), None),
        (1774746000, datetime(2026, 3, 29, 2, 0, 0), (date(2026, 3, 29), 2)),
        # Autumn 2026-10-25: 01:30:00 occurs twice (00:30Z in BST, 01:30Z in GMT)
        (1792888200, datetime(2026, 10, 25, 1, 30, 0), (date(2026, 10, 25), 3)),
        (1792891800, datetime(2026, 10, 25, 1, 30, 0), (date(2026, 10, 25), 5)),
    ],
)
def test_clock_change_roundtrip_aware(utc_ts, expected_wall, expected_sp):
    """
    Test timezone-aware Europe/London conversions across the 2026 DST transitions.

    Current vs. zoneinfo:
    - Wall-clock time, to_unixtime(), and dt2sp() assertions pass identically under both
      pytz and zoneinfo because the tzinfo offset on aware datetimes is unambiguous.
    """
    london_dt = from_unixtime(utc_ts, "Europe/London")
    assert london_dt.replace(tzinfo=None, fold=0) == expected_wall
    assert to_unixtime(london_dt) == utc_ts
    if expected_sp is not None:
        assert dt2sp(london_dt) == expected_sp


def test_from_unixtime_autumn_fold():
    """
    Test the `fold` attribute returned by `from_unixtime()` during autumn fall-back
    (2026-10-25 01:30:00 Europe/London).

    Current behaviour (pytz):
    - Both 00:30Z (first 01:30, BST) and 01:30Z (second 01:30, GMT) return `fold == 0`
      because pytz does not set PEP 495 `fold=1` on repeated wall-clock times.

    Change upon moving to zoneinfo:
    - `first_0130` (00:30Z, BST) will remain `fold == 0`.
    - `second_0130` (01:30Z, GMT) WILL CHANGE to `fold == 1`.
    """
    first_0130 = from_unixtime(1792888200, "Europe/London")
    second_0130 = from_unixtime(1792891800, "Europe/London")

    assert first_0130.fold == 0
    # CURRENT PYTZ BEHAVIOUR (will change to `assert second_0130.fold == 1` under zoneinfo):
    assert second_0130.fold == 0


@pytest.mark.parametrize(
    ("fold", "current_pytz_ts", "current_pytz_sp"),
    [
        # CURRENT PYTZ BEHAVIOUR:
        # pytz.localize() ignores `fold` and defaults to `is_dst=False` (GMT, +00:00),
        # so both fold=0 and fold=1 resolve to the second occurrence (01:30Z -> SP5).
        #
        # CHANGE UPON MOVING TO ZONEINFO:
        # - fold=0 (default on naive datetime): WILL CHANGE to 1792888200 / (date(2026, 10, 25), 3)
        #   (first occurrence: 01:30 BST = 00:30Z, SP3).
        # - fold=1: WILL REMAIN 1792891800 / (date(2026, 10, 25), 5)
        #   (second occurrence: 01:30 GMT = 01:30Z, SP5).
        (0, 1792891800, (date(2026, 10, 25), 5)),
        (1, 1792891800, (date(2026, 10, 25), 5)),
    ],
)
def test_naive_ambiguous_autumn_current_vs_fold(fold, current_pytz_ts, current_pytz_sp):
    """
    Document current pytz handling of naive ambiguous autumn datetimes
    (2026-10-25 01:30:00 Europe/London) with fold=0 and fold=1.
    """
    ambiguous_naive = datetime(2026, 10, 25, 1, 30, 0, fold=fold)
    assert to_unixtime(ambiguous_naive, "Europe/London") == current_pytz_ts
    assert dt2sp(ambiguous_naive, "Europe/London") == current_pytz_sp


@pytest.mark.parametrize(
    ("fold", "current_pytz_ts"),
    [
        # CURRENT PYTZ BEHAVIOUR:
        # 2026-03-29 01:30:00 never occurs in Europe/London (clocks skip 01:00 -> 02:00).
        # pytz.localize() ignores `fold` and applies standard time (GMT, +00:00), returning
        # 01:30Z (1774747800, which corresponds to 02:30 BST / SP3) for both fold values.
        #
        # CHANGE UPON MOVING TO ZONEINFO (unless explicit non-existent time validation is added):
        # - fold=0 (default): WILL REMAIN 1774747800 (uses pre-transition GMT +00:00 offset).
        # - fold=1: WILL CHANGE to 1774744200 (uses post-transition BST +01:00 offset -> 00:30Z).
        (0, 1774747800),
        (1, 1774747800),
    ],
)
def test_naive_nonexistent_spring_hour_current_vs_fold(fold, current_pytz_ts):
    """
    Document current pytz handling of non-existent spring wall-clock times
    (2026-03-29 01:30:00 Europe/London).
    """
    skipped_naive = datetime(2026, 3, 29, 1, 30, 0, fold=fold)
    assert to_unixtime(skipped_naive, "Europe/London") == current_pytz_ts


@pytest.mark.parametrize("testval", TEST_VALUES)
def test_sp2dt(testval):
    """Test `sp2dt()` returns a UTC-aware datetime matching `TEST_VALUES` (unchanged under zoneinfo)."""
    result = sp2dt(testval["sp"][0], testval["sp"][1])
    assert result == testval["dt"]
    assert result.tzinfo is not None


@pytest.mark.parametrize("testval", TEST_VALUES)
def test_dt2sp(testval):
    """Test `dt2sp()` with aware UTC datetimes and naive UTC datetimes (unchanged under zoneinfo)."""
    assert dt2sp(testval["dt"]) == testval["sp"]
    naive_utc = testval["dt"].replace(tzinfo=None)
    assert dt2sp(naive_utc, "UTC") == testval["sp"]
