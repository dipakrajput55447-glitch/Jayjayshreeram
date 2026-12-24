# tg_upload.py — single file
import requests
import sys
import os

BOT_TOKEN = "9002002913:AAF11F7PjvtVvC0MW0hGNuP1bsXFejoi8q0"
CHAT_ID = "8777598610"
API = f"https://api.telegram.org/bot{BOT_TOKEN}"


def upload(apk_path):
    if not os.path.isfile(apk_path):
        print(f"file nahi mili: {apk_path}")
        return False

    size_mb = os.path.getsize(apk_path) / (1024 * 1024)
    print(f"uploading {os.path.basename(apk_path)} ({size_mb:.1f} MB) → chat {CHAT_ID}")

    url = f"{API}/sendDocument"
    with open(apk_path, "rb") as f:
        files = {
            "document": (
                os.path.basename(apk_path),
                f,
                "application/vnd.android.package-archive",
            )
        }
        data = {
            "chat_id": CHAT_ID,
            "caption": f"📦 {os.path.basename(apk_path)}",
        }
        r = requests.post(url, data=data, files=files, timeout=300)

    if r.status_code == 200:
        print("done. file bhej di.")
        return True
    print(f"fail: {r.status_code} {r.text}")
    return False


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python tg_upload.py <apk_path>")
        sys.exit(1)

    upload(sys.argv[1])
