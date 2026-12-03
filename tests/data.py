from datetime import date, datetime

import pytz

TEST_VALUES = [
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
        "dt": datetime(2021, 3, 28, 23, 00, tzinfo=pytz.utc),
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

TEST_ERROR_VALUES_FOR_SP2TS = [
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

TEST_ERROR_VALUES_FOR_TS2SP = [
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
