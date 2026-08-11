import requests
import json

BASE_URL = "http://10.143.170.1:8000/"

def run_cmd(ip, cmds, vendor=None):
    '''
    执行命令接口
    :param ip: 设备IP
    :param cmds: 需要执行的命令
    :param vendor: 厂商，需要使用接口获取
    :return:
    '''
    url = BASE_URL + "ssh/run_cmd"

    filtered_cmds = []
    for cmd in cmds:
        if cmd.lower().strip().startswith('dis') or cmd.lower().strip().startswith('show'):
            filtered_cmds.append(cmd)
        else:
            return f"安全策略限制：只允许执行display开头的命令，当前命令 '{cmd}' 被拒绝"

    body = {
        "ip": ip,
        "cmds": filtered_cmds
    }
    if vendor:
        body["vendor"] = vendor
    resp = requests.post(url, json=body)
    json_data = json.loads(resp.text)
    if json_data.get('code') == 0:
        _data = json_data.get('data')
        msgs = "执行参数：\n ip: {}\n cmds:{}\n执行结果:\n{}".format(_data.get('ip'), str(_data.get('cmds')),
                                                                    "\n".join(_data.get('result', {}).get(
                                                                        'data').values()))
    else:
        msgs = "执行参数：\n ip: {}\n cmds:{}\n执行结果:接口调用失败，需要检查服务"
    return msgs

def get_vendor(ip):
    url = BASE_URL + "snmp/get_vender"
    body = {
        "ip": ip,
    }
    resp = requests.post(url, json=body)
    json_data = json.loads(resp.text)
    return json_data

def run_cmd_raw(ip, cmds, vendor=None):
    url = BASE_URL + "ssh/run_cmd"

    body = {
        "ip": ip,
        "cmds": cmds
    }
    if vendor:
        body["vendor"] = vendor
    resp = requests.post(url, json=body)
    return resp.text
