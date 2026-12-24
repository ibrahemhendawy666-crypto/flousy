"""يبعت تذكير My Money الساعة 2 بالليل بتوقيت القاهرة.

الإعدادات في سر GitHub اسمه PUSH_CONFIG، والأبلكيشن هو اللي بيعمله
(من القايمة: الإشعارات). نص الإشعار نفسه بيتكتب على الموبايل من بياناتك.
"""
import datetime, json, os, sys, time
from zoneinfo import ZoneInfo

from py_vapid import Vapid
from pywebpush import WebPushException, webpush

raw = os.environ.get("PUSH_CONFIG", "").strip()
if not raw:
    print("PUSH_CONFIG secret is not set yet; nothing to send.")
    sys.exit(0)

force = os.environ.get("FORCE") == "true"
now = datetime.datetime.now(ZoneInfo("Africa/Cairo"))
minute = now.hour * 60 + now.minute
if not force:
    # The schedule runs twice a night (winter and summer time); only the run
    # that lands between 01:40 and 02:40 Cairo time sends.
    if not 100 <= minute < 160:
        print(f"Cairo time {now:%H:%M}: outside the 02:00 window, skipping.")
        sys.exit(0)
    if minute < 120:
        wait = (120 - minute) * 60 - now.second
        print(f"Waiting {wait}s until 02:00 Cairo time.")
        time.sleep(max(0, wait))

cfg = json.loads(raw)
vapid = Vapid.from_raw(cfg["k"].encode())
try:
    r = webpush(
        subscription_info=cfg["s"],
        data=json.dumps({"t": "daily"}),
        vapid_private_key=vapid,
        vapid_claims={"sub": "https://ibrahemhendawy666-crypto.github.io"},
        ttl=6 * 3600,
        headers={"Urgency": "high"},
    )
    print("Sent:", r.status_code)
except WebPushException as e:
    code = e.response.status_code if e.response is not None else "?"
    print("Push failed:", code, e)
    if code in (404, 410):
        print("The phone's subscription expired. Open My Money > الإشعارات, copy the new code and update PUSH_CONFIG.")
    sys.exit(1)
