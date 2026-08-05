from functions.func_switch import run_cmd, get_vendor
from functions.func_message import sendMessage
from functions.func_cmdb import search_device_list


# --------------------------
# MCP 工具定义 (纯手写，不依赖 SDK)
# --------------------------
MCP_TOOLS_prompt = [
    {
        "name": "run_cmd",
        "description": "登录交换机设备执行命令，获取执行结果",
        "inputSchema": {
            "type": "object",
            "properties": {
                "ip": {"type": "string", "description": "交换机IP"},
                "cmds": {"type": "array", "description": "需要执行的命令列表"},
                "vendor": {"type": "string", "description": "设备厂商，没有获取到具体的信息就不填，可选[h3c/huawei/cisco_nx (nx系列)/cisco_xr(非nx系列)] "},
            },
            "required": ["ip", "cmds"]
        }
    },
    {
        "name": "search_device_list",
        "description": "通过设备名或者描述信息，返回匹配的设备列表，获取设备IP地址",
        "inputSchema": {
            "type": "object",
            "properties": {
                "search_key": {"type": "string", "description": "关键字"},
            },
            "required": ["search_key"]
        }
    }
]


MCP_TOOLS = {
    "run_cmd": run_cmd,
    "search_device_list": search_device_list,
}