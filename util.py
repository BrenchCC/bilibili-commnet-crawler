import os
import requests
import re

import hashlib
from typing import Any
from urllib.parse import quote, urlencode

__all__ = ['log', 'send_req', 'bv_to_oid', 'get_w_rid', 'clean_text']


_CMAP = {
        'red': '\033[31m',      # 红色
        'green': '\033[32m',    # 绿色
        'yellow': '\033[33m',   # 黄色
        'blue': '\033[34m',     # 蓝色
        'cyan': '\033[36m',     # 青色
        'bold': '\033[1m',      # 粗体
        'reset': '\033[0m'      # 重置
    }


def _print(msg, color, symbol=''):
    color_code = _CMAP.get(color, '')
    reset = _CMAP['reset']
    print(f"{color_code}{symbol} {msg}{reset}")


class _Logger:
    """简单的彩色日志类"""
    @staticmethod
    def info(msg):
        _print(msg, 'cyan', '[info]')

    @staticmethod
    def success(msg):
        _print(msg, 'green', '[success]')

    @staticmethod
    def error(msg):
        _print(msg, 'red', '[error]')

    @staticmethod
    def warn(msg):
        _print(msg, 'yellow', '[warning]')

    @staticmethod
    def title(msg):
        bold = _CMAP['bold']
        blue = _CMAP['blue']
        reset = _CMAP['reset']
        print(f"\n{bold}{blue}=== {msg} ==={reset}\n")


log = _Logger()


def load_file(file: str) -> Any:
    if not os.path.exists(file):
        raise FileNotFoundError(f"File '{file}' does not exist.")
    with open(file, 'r', encoding='utf-8') as f:
        return f.read().strip()


cookie = load_file('cookie.txt')
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36 Edg/136.0.0.0",
    "Referer": "https://t.bilibili.com/",
    "Cookie": cookie
}


def send_req(url: str, params: dict = None) -> requests.Response:
    resp = requests.get(url, headers=headers, params=params)
    resp.raise_for_status()
    resp.encoding = "utf-8"

    return resp


def bv_to_oid(bv):
    url = f'https://www.bilibili.com/video/{bv}'
    resp = send_req(url)
    content = resp.text

    aid_regx = '"aid":(.*?),"bvid":"{}"'.format(bv)
    video_aid = re.findall(aid_regx, content)[0]

    return video_aid


def get_w_rid(date, NextPage, oid):
    params = {
        "mode": 2,
        "oid": oid,
        "pagination_str": NextPage,
        "plat": 1,
        "type": 1,
        "web_location": 1315875,
        "wts": date
    }
    m = urlencode(params, quote_via=quote)

    string = m + "ea1db124af3c7062474693fa704f4ff8"
    w_rid = hashlib.md5(string.encode("utf-8")).hexdigest()

    return w_rid


def clean_text(text):
    if not text:
        return ""
    return ' '.join(text.replace('\n', ' ').replace('\r', ' ').split())
