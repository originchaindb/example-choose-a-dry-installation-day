"""Preview in a sandbox. External connections require an explicit command-line flag."""
from pathlib import Path
import os
import re
import sys
import json
from urllib.parse import urlsplit
import httpx
from originchain import Client
from run import QUESTIONS

def required(name):
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit("Set " + name + " using a secret manager or a private shell.")
    return value


def get(url, **options):
    response = httpx.get(url, timeout=20, follow_redirects=False, **options)
    if not response.is_success:
        raise SystemExit(f"Service returned HTTP {response.status_code}. Check permissions and endpoint.")
    return response.json()


with Client.from_env() as db:
    selected = db.sql.run(QUESTIONS[1]).rows

print("OriginChainDB sample",selected)
if sys.argv[1:] == ["--fetch"]:
    days = get("https://api.open-meteo.com/v1/forecast", params={"latitude":48.86, "longitude":2.35,
               "daily":"precipitation_sum","timezone":"auto","forecast_days":3})["daily"]
    print("Forecast via Open-Meteo", [day for day,mm in zip(days["time"],days["precipitation_sum"]) if mm==0])
