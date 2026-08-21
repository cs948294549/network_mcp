import time
import requests
import json
from hashlib import md5
from configs.config import sk


def search_device_list(search_key):
    try:
        url = "http://netops.vdian.net/api/collector/getfullsearch"
        tk = str(int(time.time()))
        headers = {
            "apptime": tk,
            "key": "mcp_api",
            "secret": md5((sk + tk).encode("utf-8")).hexdigest(),
        }
        body = {"query": search_key}
        resp = requests.post(url, headers=headers, json=body)
        return resp.text
    except Exception as e:
        return json.dumps({"msg": "failed: " + str(e), "data": []}, ensure_ascii=False)