import os
from dotenv import load_dotenv

# 自动向上查找根目录的.env文件并加载
load_dotenv()

api_key = os.getenv("DEEPSEEK_API_KEY")
base_url = os.getenv("DEEPSEEK_BASE_URL")

if api_key:
    # api_key[:6] 是 Python 切片，等价于 Java 的 apiKey.substring(0, 6)
    print("读取成功！ key 前缀：", api_key[:6] + "****")
    print("Base Url：", base_url)
else:
    print("读取失败！请检查 .env 文件路径和变量名。")