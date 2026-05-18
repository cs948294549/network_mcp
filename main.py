from flask import Flask, request, Response, jsonify
import json
from functools import wraps
from functions.mcp_interface import MCP_TOOLS, MCP_TOOLS_prompt


app = Flask(__name__)

# ======================
# 1. OAuth2 合法令牌（可配置多用户）
# ======================
VALID_OAUTH_TOKENS = {
    "mcp-token-123": {"username": "admin", "user_id": 1},
}

# ======================
# 2. OAuth2 认证装饰器
# ======================
def oauth2_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "Unauthorized - Bearer token required"}), 401

        token = auth_header.split("Bearer ")[-1].strip()
        user = VALID_OAUTH_TOKENS.get(token)

        if not user:
            return jsonify({"error": "Unauthorized - invalid token"}), 401

        # 把用户信息传到视图函数
        request.user = user
        return f(*args, **kwargs)
    return decorated

# ======================
# 【关键】MCP 标准 OAuth 发现接口（解决 404）
# ======================
@app.route("/.well-known/oauth-authorization-server")
@app.route("/.well-known/openid-configuration")
def oidc_discovery():
    base_url = request.host_url.rstrip("/")
    return {
        "issuer": base_url,
        "token_endpoint": f"{base_url}/token",
        "authorization_endpoint": f"{base_url}/authorize",
        "response_types_supported": ["token"],
        "token_endpoint_auth_methods_supported": ["none"],
    }

@app.route("/.well-known/oauth-protected-resource")
def oauth_protected_resource():
    return jsonify({
        "resource": "mcp-server",
        "authorization_server": request.host_url + ".well-known/oauth-authorization-server"
    })

# --------------------------
# 核心端点
# --------------------------
@app.route("/mcp", methods=["GET", "POST"])
@oauth2_required
def sse_endpoint():
    if request.method == "POST":
        try:
            req_data = request.get_json(force=True)
        except Exception:
            return jsonify({"error": "Invalid JSON"}), 400

        resp_data = handle_mcp_request(req_data)
        print(request.user, "发送==sse==", resp_data)
        return jsonify(resp_data)


# --------------------------
# MCP 逻辑纯手写实现
# --------------------------
def handle_mcp_request(req):
    method = req.get("method")
    req_id = req.get("id")
    print("收到消息==sse==", req)
    if method == "initialize":
        return {
            "jsonrpc": "2.0", "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "my-server", "version": "1.0.0"}
            }
        }
    elif method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    elif method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": MCP_TOOLS_prompt}}
    elif method == "tools/call":
        func_params = req.get("params", {})

        func_name = func_params.get("name", "")
        if func_name in MCP_TOOLS:
            result = MCP_TOOLS[func_name](**func_params.get("arguments", {}))
            return {
                "jsonrpc": "2.0", "id": req_id,
                "result": {"content": [{"type": "text", "text": result}]}
            }
        else:
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": "tool Not found"}}
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": "Not found"}}


if __name__ == "__main__":
    print("Starting server on http://0.0.0.0:8000")
    app.run(host="0.0.0.0", port=8000, debug=True)