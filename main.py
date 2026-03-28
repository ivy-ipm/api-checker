import requests
import time

WEBHOOK_URL = "https://discord.com/api/webhooks/1485934219401367613/hLwpOdifMAfWYe1trDJZeV0lBkhTbmIzF0btGUKfPFLPjIkO14m3_5d4v2NWa8O3MJVx"
API_URL = "https://api.slin.dev/grab-status/v1/status"

while True:
    try:
        r = requests.get(API_URL, timeout=10)
        data = r.json()
        if data.get("status") == "online":
            embed = {
                "embeds": [{
                    "title": "SLINDEV API IS UP",
                    "description": data.get("message", "No message provided"),
                    "color": 3066993
                }]
            }
        else:
            embed = {
                "embeds": [{
                    "title": "SLINDEV API IS DOWN",
                    "description": data.get("error", "No error message provided"),
                    "color": 15158332
                }]
            }
        requests.post(WEBHOOK_URL, json=embed)
    except:
        embed = {
            "embeds": [{
                "title": "SLINDEV API IS DOWN",
                "description": "Failed to reach the API",
                "color": 15158332
            }]
        }
        requests.post(WEBHOOK_URL, json=embed)
    time.sleep(300)
