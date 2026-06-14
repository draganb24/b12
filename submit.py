import json
import hmac
import hashlib
from datetime import datetime, timezone

import requests

URL = "https://b12.io/apply/submission"
SECRET = "hello-there-from-b12"

NAME = "Dragan Bjelica"
EMAIL = "draganbjelica12@gmail.com"
RESUME_LINK = "https://www.linkedin.com/in/dragan-bjelica-06b6b2207/"

payload = {
    "action_run_link": "ACTION_RUN_LINK_PLACEHOLDER",
    "email": EMAIL,
    "name": NAME,
    "repository_link": "REPOSITORY_LINK_PLACEHOLDER",
    "resume_link": RESUME_LINK,
    "timestamp": datetime.now(timezone.utc)
    .isoformat(timespec="milliseconds")
    .replace("+00:00", "Z"),
}

payload["repository_link"] = __import__("os").environ["REPOSITORY_LINK"]
payload["action_run_link"] = __import__("os").environ["ACTION_RUN_LINK"]

body = json.dumps(
    payload,
    sort_keys=True,
    separators=(",", ":"),
    ensure_ascii=False
).encode("utf-8")

signature = hmac.new(
    SECRET.encode("utf-8"),
    body,
    hashlib.sha256
).hexdigest()

headers = {
    "Content-Type": "application/json",
    "X-Signature-256": f"sha256={signature}"
}

response = requests.post(
    URL,
    data=body,
    headers=headers,
    timeout=30
)

response.raise_for_status()

result = response.json()

print("Submission receipt:")
print(result["receipt"])