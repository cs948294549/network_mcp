import requests
import json
from config import key, secret, identify

def search_device_list(search_key, search_value):
    url = "http://192.168.170.252:8000/cmdb/cmdb"
    headers = {
        "key": key,
        "secret": secret,
    }
    body = {}
    body[search_key] = search_value
    resp = requests.post(url, headers=headers, json=body)
    json_data = json.loads(resp.text)
    return json_data

def search_gateway_list(search_key, search_value):
    url = "http://192.168.170.252:8000/cmdb/cmdb"
    headers = {
        "key": key,
        "secret": secret,
    }
    body = {}
    body[search_key] = search_value
    resp = requests.post(url, headers=headers, json=body)
    json_data = json.loads(resp.text)
    return json_data