"""
Utility for generating a list of transition date timestamps for use in sp2ts.
Always test the outputs carefully in case there have been changes in the behaviour of zoneinfo or
datetime!

Jamie Taylor
2024-02-20
"""

from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

import pandas as pd

from sp2ts import to_unixtime


def main():
    tz = ZoneInfo("Europe/London")
    start_date = date(1990, 1, 1)
    end_date = date(2037, 12, 31)
    all_dates = [start_date + timedelta(days=i) for i in range((end_date - start_date).days + 1)]
    transition_dates = pd.DataFrame(
        [
            [d.year, d, to_unixtime(datetime.combine(d, time(0)), timezone_="UTC")]
            for d in all_dates
            if datetime.combine(d, time(0), tzinfo=tz).utcoffset()
            != datetime.combine(d + timedelta(days=1), time(0), tzinfo=tz).utcoffset()
        ],
        columns=["year", "transition_date", "transition_date_ts"],
    )
    transition_dates["transition_number"] = (
        transition_dates.groupby("year")["transition_date"].rank().astype("Int64")
    )
    transition_dates_ = (
        transition_dates.set_index(["year", "transition_number"])
        .unstack(level=-1)
        .reset_index()
        .reset_index()
        .values
    )
    print(
        "TRANSITION_DATES_TS = [\n   ",
        "\n    ".join([f"({t[4]}, {t[5]}), # {t[1]}: {t[2]}, {t[3]}" for t in transition_dates_]),
        "\n]",
    )


if __name__ == "__main__":
    main()
