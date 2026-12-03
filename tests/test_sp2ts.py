"""
Unit tests for the sp2ts library.

.. code:: console

    $ python tests\test_sp2ts.py

Jamie Taylor 2020-03-31
"""

import unittest
from datetime import date, datetime

import pytest
import pytz

from sp2ts import dt2sp, from_unixtime, sp2dt, sp2ts, to_unixtime, ts2sp

TEST_VALUES = [  # Should probably load these from file or at least a separate module for neatness
    # --- Test SP 24 around clock change ---
    # 2020-03-28 SP24 (GMT) <-> SP ending 2020-03-28T12:00:00Z <-> SP ending 1585396800
    {
        "sp": (date(2020, 3, 28), 24),
        "dt": datetime(2020, 3, 28, 12, tzinfo=pytz.utc),
        "ts": 1585396800,
    },
    # 2020-03-29 SP24 (GMT...BST) <-> SP ending 2020-03-29T12:00:00Z <-> SP ending 1585483200
    {
        "sp": (date(2020, 3, 29), 24),
        "dt": datetime(2020, 3, 29, 12, tzinfo=pytz.utc),
        "ts": 1585483200,
    },
    # 2020-03-30 SP24 (BST) <-> SP ending 2020-03-30T11:00:00Z <-> SP ending 1585566000
    {
        "sp": (date(2020, 3, 30), 24),
        "dt": datetime(2020, 3, 30, 11, tzinfo=pytz.utc),
        "ts": 1585566000,
    },
    # 2019-10-26 SP24 (BST) <-> SP ending 2019-10-26T11:00:00Z <-> SP ending 1572087600
    {
        "sp": (date(2019, 10, 26), 24),
        "dt": datetime(2019, 10, 26, 11, tzinfo=pytz.utc),
        "ts": 1572087600,
    },
    # 2019-10-27 SP24 (BST...GMT) <-> SP ending 2019-10-27T11:00:00Z <-> SP ending 1572174000
    {
        "sp": (date(2019, 10, 27), 24),
        "dt": datetime(2019, 10, 27, 11, tzinfo=pytz.utc),
        "ts": 1572174000,
    },
    # 2019-10-28 SP24 (GMT) <-> SP ending 2019-10-28T12:00:00Z <-> SP ending 1572264000
    {
        "sp": (date(2019, 10, 28), 24),
        "dt": datetime(2019, 10, 28, 12, tzinfo=pytz.utc),
        "ts": 1572264000,
    },
    # --- Test SP at start end end of day around clock change ---
    # 2021-03-27 SP1 (GMT) (48 SPs) <-> SP ending 2021-03-27T00:30:00Z <-> SP ending 1616805000
    {
        "sp": (date(2021, 3, 27), 1),
        "dt": datetime(2021, 3, 27, 0, 30, tzinfo=pytz.utc),
        "ts": 1616805000,
    },
    # 2021-03-27 SP48 (GMT) (48 SPs) <-> SP ending 2021-03-28T00:00:00Z <-> SP ending 1616889600
    {
        "sp": (date(2021, 3, 27), 48),
        "dt": datetime(2021, 3, 28, 0, 0, tzinfo=pytz.utc),
        "ts": 1616889600,
    },
    # 2021-03-28 SP1 (GMT...BST) (46 SPs) <-> SP ending 2021-03-28T00:30:00Z <-> SP ending 1616891400
    {
        "sp": (date(2021, 3, 28), 1),
        "dt": datetime(2021, 3, 28, 0, 30, tzinfo=pytz.utc),
        "ts": 1616891400,
    },
    # 2021-03-28 SP46 (GMT...BST) (46 SPs) <-> SP ending 2021-03-28T23:00:00Z <-> SP ending 1616972400
    {
        "sp": (date(2021, 3, 28), 46),
        "dt": datetime(2021, 3, 28, 23, 30, tzinfo=pytz.utc),
        "ts": 1616972400,
    },
    # 2021-03-29 SP1 (BST) (48 SPs) <-> SP ending 2021-03-28T23:30:00Z <-> SP ending 1616974200
    {
        "sp": (date(2021, 3, 29), 1),
        "dt": datetime(2021, 3, 28, 23, 30, tzinfo=pytz.utc),
        "ts": 1616974200,
    },
    # 2021-03-29 SP2 (BST) (48 SPs) <-> SP ending 2021-03-29T00:00:00Z <-> SP ending 1616976000
    {
        "sp": (date(2021, 3, 29), 2),
        "dt": datetime(2021, 3, 29, 0, 0, tzinfo=pytz.utc),
        "ts": 1616976000,
    },
    # 2021-03-29 SP3 (BST) (48 SPs) <-> SP ending 2021-03-29T00:30:00Z <-> SP ending 1616977800
    {
        "sp": (date(2021, 3, 29), 3),
        "dt": datetime(2021, 3, 29, 0, 30, tzinfo=pytz.utc),
        "ts": 1616977800,
    },
    # 2021-10-30 SP1 (BST) (48 SPs) <-> SP ending 2021-10-29T23:30:00Z <-> SP ending 1635550200
    {
        "sp": (date(2021, 10, 30), 1),
        "dt": datetime(2021, 10, 29, 23, 30, tzinfo=pytz.utc),
        "ts": 1635550200,
    },
    # 2021-10-30 SP48 (BST) (48 SPs) <-> SP ending 2021-10-30T23:00:00Z <-> SP ending 1635634800
    {
        "sp": (date(2021, 10, 30), 48),
        "dt": datetime(2021, 10, 30, 23, 0, tzinfo=pytz.utc),
        "ts": 1635634800,
    },
    # 2021-10-31 SP1 (BST..GMT) (50 SPs) <-> SP ending 2021-10-30T23:30:00Z <-> SP ending 1635636600
    {
        "sp": (date(2021, 10, 31), 1),
        "dt": datetime(2021, 10, 30, 23, 30, tzinfo=pytz.utc),
        "ts": 1635636600,
    },
    # 2021-10-31 SP48 (BST..GMT) (50 SPs) <-> SP ending 2021-10-31T23:00:00Z <-> SP ending 1635721200
    {
        "sp": (date(2021, 10, 31), 48),
        "dt": datetime(2021, 10, 31, 23, 0, tzinfo=pytz.utc),
        "ts": 1635721200,
    },
    # 2021-10-31 SP50 (BST..GMT) (50 SPs) <-> SP ending 2021-11-01T00:00:00Z <-> SP ending 1635724800
    {
        "sp": (date(2021, 10, 31), 50),
        "dt": datetime(2021, 11, 1, 0, 0, tzinfo=pytz.utc),
        "ts": 1635724800,
    },
    # 2021-11-01 SP1 (GMT) (48 SPs) <-> SP ending 2021-11-01T00:30:00Z <-> SP ending 1635726600
    {
        "sp": (date(2021, 11, 1), 1),
        "dt": datetime(2021, 11, 1, 0, 30, tzinfo=pytz.utc),
        "ts": 1635726600,
    },
    # 2021-11-01 SP48 (GMT) (48 SPs) <-> SP ending 2021-11-02T00:00:00Z <-> SP ending 1635811200
    {
        "sp": (date(2021, 11, 1), 48),
        "dt": datetime(2021, 11, 2, 0, 0, tzinfo=pytz.utc),
        "ts": 1635811200,
    },
    # --- Spring 2026-03-29 (46 SPs): 01:00 GMT jumps to 02:00 BST ---
    # Behaviour is identical under pytz and zoneinfo (unambiguous UTC timestamps).
    # SP2: 00:30Z < t <= 01:00Z (00:30..01:00 GMT)
    {
        "sp": (date(2026, 3, 29), 2),
        "dt": datetime(2026, 3, 29, 1, 0, tzinfo=pytz.utc),
        "ts": 1774746000,
    },
    # SP3: 01:00Z < t <= 01:30Z (02:00..02:30 BST; 01:00..01:59 local wall-clock skipped)
    {
        "sp": (date(2026, 3, 29), 3),
        "dt": datetime(2026, 3, 29, 1, 30, tzinfo=pytz.utc),
        "ts": 1774747800,
    },
    # --- Autumn 2026-10-25 (50 SPs): 02:00 BST falls back to 01:00 GMT ---
    # Behaviour is identical under pytz and zoneinfo (unambiguous UTC timestamps).
    # SP3: 00:00Z < t <= 00:30Z (01:00..01:30 BST, first occurrence / fold=0)
    {
        "sp": (date(2026, 10, 25), 3),
        "dt": datetime(2026, 10, 25, 0, 30, tzinfo=pytz.utc),
        "ts": 1792888200,
    },
    # SP4: 00:30Z < t <= 01:00Z (01:30..02:00 BST, first occurrence / fold=0)
    {
        "sp": (date(2026, 10, 25), 4),
        "dt": datetime(2026, 10, 25, 1, 0, tzinfo=pytz.utc),
        "ts": 1792890000,
    },
    # SP5: 01:00Z < t <= 01:30Z (01:00..01:30 GMT, second occurrence / fold=1)
    {
        "sp": (date(2026, 10, 25), 5),
        "dt": datetime(2026, 10, 25, 1, 30, tzinfo=pytz.utc),
        "ts": 1792891800,
    },
    # SP6: 01:30Z < t <= 02:00Z (01:30..02:00 GMT, second occurrence / fold=1)
    {
        "sp": (date(2026, 10, 25), 6),
        "dt": datetime(2026, 10, 25, 2, 0, tzinfo=pytz.utc),
        "ts": 1792893600,
    },
]


class sp2tsTestCase(unittest.TestCase):
    """Tests for `sp2ts.py`."""

    def test_to_unixtime(self):
        """
        Test the `to_unixtime()` function with several test cases generated using
        http://www.epochconverter.com/

        Test datetimes:
            2020-03-28 12:34:56 (GMT) -> 2020-03-28T12:34:56Z -> 1585398896
            2020-03-29 12:34:56 (BST) -> 2020-03-29T11:34:56Z -> 1585481696
        """
        dt_no_dst_naive = datetime(2020, 3, 28, 12, 34, 56, tzinfo=None)
        dt_no_dst_aware = pytz.timezone("Europe/London").localize(dt_no_dst_naive)
        dt_dst_naive = datetime(2020, 3, 29, 12, 34, 56, tzinfo=None)
        dt_dst_aware = pytz.timezone("Europe/London").localize(dt_dst_naive)
        # Test with tz_info in the datetime object  (i.e. tz-aware datetime)
        self.assertEqual(to_unixtime(dt_no_dst_aware), 1585398896)
        self.assertEqual(to_unixtime(dt_dst_aware), 1585481696)
        # Test with separate tz_info
        self.assertEqual(to_unixtime(dt_no_dst_naive, "Europe/London"), 1585398896)
        self.assertEqual(to_unixtime(dt_dst_naive, "Europe/London"), 1585481696)
        # Test validations
        self.assertRaises(ValueError, to_unixtime, dt_no_dst_naive)
        self.assertRaises(ValueError, to_unixtime, dt_dst_naive)

    def test_from_unixtime(self):
        """
        Test the `from_unixtime()` function with several test cases generated using
        http://www.epochconverter.com/

        Test datetimes:
            2020-03-28 12:34:56 (GMT) <-> 2020-03-28T12:34:56Z <-> 1585398896
            2020-03-29 12:34:56 (BST) <-> 2020-03-29T11:34:56Z <-> 1585481696
        """
        d1 = datetime(2020, 3, 28, 12, 34, 56, tzinfo=None)
        d2 = datetime(2020, 3, 29, 12, 34, 56, tzinfo=None)
        dt_no_dst_aware = pytz.timezone("Europe/London").localize(d1)
        dt_no_dst_aware_utc = datetime(2020, 3, 28, 12, 34, 56, tzinfo=pytz.utc)
        dt_dst_aware = pytz.timezone("Europe/London").localize(d2)
        dt_dst_aware_utc = datetime(2020, 3, 29, 11, 34, 56, tzinfo=pytz.utc)
        # Test with no tz_info in datetime object and no tz_info passed
        self.assertEqual(from_unixtime(1585398896), dt_no_dst_aware_utc)
        self.assertEqual(from_unixtime(1585481696), dt_dst_aware_utc)
        # Test with no tz_info in datetime object and tz_info passed
        self.assertEqual(from_unixtime(1585398896, "Europe/London"), dt_no_dst_aware)
        self.assertEqual(from_unixtime(1585481696, "Europe/London"), dt_dst_aware)
        self.assertEqual(from_unixtime(1585398896, "UTC"), dt_no_dst_aware_utc)
        self.assertEqual(from_unixtime(1585481696, "UTC"), dt_dst_aware_utc)

    def test_sp2ts(self):
        """
        Test the `sp2ts()` function.

        See circulars from Elexon in the Docs directory for settlement period convention on days
        where GB transitions from GMT to BST and vice versa.

        Use TEST_VALUES and also test raise error on bad date or SP (especially long-day/short-day
        during clock change).
        """
        for testval in TEST_VALUES:
            with self.subTest(test_type="values", sp=testval["sp"]):
                self.assertEqual(sp2ts(testval["sp"][0], testval["sp"][1]), testval["ts"])
        error_test_values = [
            # SP is not int -> TypeError
            {"sp": (date(2021, 3, 27), "1"), "error": TypeError},
            {"sp": (date(2021, 3, 27), "one"), "error": TypeError},
            {"sp": (date(2021, 3, 27), 1.0), "error": TypeError},
            # Date is not datetime.date -> TypeError
            {"sp": ("date(2021, 3, 27)", 1), "error": TypeError},
            {"sp": ("2021-03-21", 1), "error": TypeError},
            {"sp": (datetime(2021, 3, 27), 1), "error": TypeError},
            {"sp": (1616803200, 1), "error": TypeError},
            # SP doesn't exist -> ValueError
            {"sp": (date(2021, 3, 27), 0), "error": ValueError},
            {"sp": (date(2021, 3, 27), 49), "error": ValueError},
            {"sp": (date(2021, 3, 28), 0), "error": ValueError},
            {"sp": (date(2021, 3, 28), 47), "error": ValueError},
            {"sp": (date(2021, 3, 29), 49), "error": ValueError},
            {"sp": (date(2021, 10, 30), 49), "error": ValueError},
            {"sp": (date(2021, 10, 31), 51), "error": ValueError},
            {"sp": (date(2021, 11, 1), 49), "error": ValueError},
        ]
        for testval in error_test_values:
            with (
                self.subTest(test_type="errors", sp=testval["sp"]),
                self.assertRaises(testval["error"]),
            ):
                sp2ts(date_=testval["sp"][0], sp_=testval["sp"][1])

    def test_ts2sp(self):
        """
        Test the `ts2sp()` function.

        See circulars from Elexon in the Docs directory for settlement period convention on days
        where GB transitions from GMT to BST and vice versa.

        Use TEST_VALUES and also test raise error when timestamp is wrong type or doesn't exist or
        isn't a 30 min interval.
        """
        for testval in TEST_VALUES:
            with self.subTest(test_type="values", ts=testval["ts"]):
                self.assertEqual(ts2sp(testval["ts"]), testval["sp"])
        error_test_values = [
            # TS is not int -> TypeError
            {"ts": "1585396800", "error": TypeError},
            {"ts": 1585396800.0, "error": TypeError},
            {"ts": datetime(2020, 3, 28, 12, tzinfo=pytz.utc), "error": TypeError},
            # TS does not fall on 30 min interval -> ValueError
            {"ts": 1585396799, "error": ValueError},
            {"ts": 1585396801, "error": ValueError},
            {"ts": 1585397700, "error": ValueError},
            # TS doesn't exist or is outside supported range
            {"ts": -1, "error": ValueError},
            ## Min supported datetime is 1990-03-25T00:00:00Z i.e. 638323200
            {"ts": 638321400, "error": ValueError},
            ## Max supported datetime is 2037-10-25T00:00:00Z i.e. 2140041600
            {"ts": 2140043400, "error": ValueError},
        ]
        for testval in error_test_values:
            with (
                self.subTest(test_type="errors", sp=testval["ts"]),
                self.assertRaises(testval["error"]),
            ):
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


if __name__ == "__main__":
    unittest.main()
