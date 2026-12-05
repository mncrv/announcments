import re
from urllib.parse import urlparse

from .. import utils

def has_links(*args: str) -> bool:
    links = False
    for text in args:
        link = re.findall(r'https?://[^\s<>"]+', text)
        links = True if link else False

    return links

def is_valid_url(url: str) -> bool:
    parsed = urlparse(url.strip())

    return parsed.scheme in ("http", "https") and bool(parsed.netloc)

def check_on_errors(*texts: str, date: str, image_url: str = "") -> bool:
    error = False
    if has_links(*texts):
        error = True
    if image_url.strip() and not is_valid_url(image_url):
        error = True
    if utils.get_time_from_str(date_str=date) < utils.get_current_time_msk():
        error = True
    return error