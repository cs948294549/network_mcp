import requests
import json
from config import key, secret, identify


def run_cmd(ip, cmds, vendor=None):
    '''
    执行命令接口
    :param ip: 设备IP
    :param cmds: 需要执行的命令
    :param vendor: 厂商，需要使用接口获取
    :return:
    '''
    url = "http://192.168.170.252:8000/ssh/run_cmd"
    headers = {
        "key": key,
        "secret": secret,
    }

    filtered_cmds = []
    for cmd in cmds:
        if cmd.lower().startswith('display') or cmd.lower().startswith('dis'):
            filtered_cmds.append(cmd)
        else:
            return f"安全策略限制：只允许执行display开头的命令，当前命令 '{cmd}' 被拒绝"

    body = {
        "ip": ip,
        "cmds": filtered_cmds,
        "identify": identify,
    }
    if vendor:
        body["vendor"] = vendor
    resp = requests.post(url, headers=headers, json=body)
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
    url = "http://192.168.170.252:8000/snmp/get_vender"
    headers = {
        "key": key,
        "secret": secret,
    }
    body = {
        "ip": ip,
    }
    resp = requests.post(url, headers=headers, json=body)
    json_data = json.loads(resp.text)
    return json_data
