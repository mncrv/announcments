import re
from .. import utils

def has_links(*args: str) -> bool:
    links = False
    for text in args:
        link = re.findall(r'https?://[^\s<>"]+', text)
        links = True if link else False

    return links

def check_on_errors(*texts: str, date: str) -> bool:
    error = False
    if has_links(*texts):
        error = True
    if utils.get_time_from_str(date_str=date) < utils.get_current_time_msk():
        error = True
    return error