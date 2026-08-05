docker run -d -p 8080:5000 \
  -e PYTHONUNBUFFERED=1 \
  -v /root/docker_apps/network_mcp/logs:/app/logs \
  -v /root/docker_apps/network_mcp/configs:/app/configs \
  --name mcp_server network_mcp:v1