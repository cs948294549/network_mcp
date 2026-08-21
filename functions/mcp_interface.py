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
        "description": "通过设备名、SN、IP等信息快速搜索设备，返回设备列表、ARP列表、LLDP信息、mac地址表、接口地址表等相关信息",
        "inputSchema": {
            "type": "object",
            "properties": {
                "search_key": {"type": "string", "description": "关键字对于设备可模糊匹配，如 dc19 csw"},
            },
            "required": ["search_key"]
        }
    }
]


MCP_TOOLS = {
    "run_cmd": run_cmd,
    "search_device_list": search_device_list,
}