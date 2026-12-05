from datetime import datetime, timezone, timedelta, time

def date_to_timestamp(date_str: str) -> list:
    dt = datetime.strptime(date_str, "%d.%m.%Y %H:%M")
    dt = dt - timedelta(hours=3)
    dt = dt.replace(tzinfo=timezone.utc)
    timestamp = int(dt.timestamp())
    
    return [timestamp, dt]

def get_time_from_str(date_str: str) -> datetime:
    dt = datetime.strptime(date_str, "%d.%m.%Y %H:%M")
    dt = dt.replace(tzinfo=timezone.utc)

    return dt

def get_current_time_msk() -> datetime:
    current_datetime = datetime.now(tz=timezone.utc)
    msk_now = current_datetime + timedelta(hours=3)

    return msk_now

def is_time_in_range(start_hour: int, end_hour: int) -> bool:
    now = get_current_time_msk().time()
    start_time = time(start_hour, 0)
    end_time = time(end_hour, 0)

    return start_time <= now <= end_time

