import json
from tables.DeviceDB import DeviceDB

def search_device_list(search_key):
    try:
        db = DeviceDB()
        dev_list = db.getDeviceList({"hostname_reg": search_key})
        return json.dumps({"msg": "success", "data": dev_list}, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"msg": "failed: " + str(e), "data": []}, ensure_ascii=False)