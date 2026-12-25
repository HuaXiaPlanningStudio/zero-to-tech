import requests

# 使用国内可访问的接口（如返回本机IP的清华源或其他）
resp = requests.get("http://httpbin.org/ip")  # 或 https://ip.360.cn/IPShare/info
print(resp.json())