from tables.DeviceDB import DeviceDB

def search_device_list(search_key):
    try:
        db = DeviceDB()
        dev_list = db.getDeviceList({"hostname_reg": search_key})
        return {"msg": "success", "data": dev_list}
    except Exception as e:
        return {"msg": "failed"+str(e), "data": []}