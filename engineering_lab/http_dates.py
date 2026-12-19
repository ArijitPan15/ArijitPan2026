"""Format aware datetimes as GMT HTTP-date strings."""

from datetime import datetime,timezone,timedelta
from email.utils import format_datetime

def http_date(value):
    if value.utcoffset() is None:
        raise ValueError("timezone required")
    return format_datetime(value.astimezone(timezone.utc),usegmt=True)


def test():
    assert http_date(datetime(2026,1,1,5,30,tzinfo=timezone(timedelta(hours=5,minutes=30))))=="Thu, 01 Jan 2026 00:00:00 GMT"


if __name__ == "__main__":
    test()
