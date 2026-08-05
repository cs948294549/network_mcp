import requests
import json

def sendMessage(msg, msg_type, receiver):
    url = "http://192.168.170.252:8000/popo/sendMsg"
    if msg_type == "p2p":
        body = {
            "msg": msg,
            "to": receiver,
        }
    else:
        body = {
            "msg": msg,
            "team_id": receiver
        }
    resp = requests.post(url, json=body)
    json_data = json.loads(resp.text)
    return json_data
