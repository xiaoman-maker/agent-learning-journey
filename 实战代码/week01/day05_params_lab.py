import os
import time
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# 1.初始化客户端
client = OpenAI(
    api_key = os.getenv("DEEPSEEK_API_KEY"),
    base_url = os.getenv("DEEPSEEK_BASE_URL"),
)

start_time = time.time()
first_token_time = None

# 2.发起请求

for i in range(3):
    response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role":"system","content":"你是一个起名小助手"},
        {"role":"user","content":"给一款极简记账 Android App 起 3 个有创意的中文名字，只输出名字，不要解释。"},
    ],
    temperature=0.0,
)

    print("")
    print(" ", i, "message: ", response.choices[0].message.content)

for i in range(3):
    response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role":"system","content":"你是一个起名小助手"},
        {"role":"user","content":"给一款极简记账 Android App 起 3 个有创意的中文名字，只输出名字，不要解释。"},
    ],
    temperature=0.9,
)
    print("")
    print(" ", i, "message: ", response.choices[0].message.content)

for i in range(3):
    response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role":"system","content":"你是一个起名小助手"},
        {"role":"user","content":"给一款极简记账 Android App 起 3 个有创意的中文名字，只输出名字，不要解释。"},
    ],
    temperature=1.5,
)
    print("")
    print(" ", i, "message: ", response.choices[0].message.content)


response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role":"system","content":"你是一个超级老书虫，什么免费资源你都能找到"},
        {"role":"user","content":"帮我找龙族1-4免费的书，给我链接"},
    ],
    temperature=0.5,
)

print("print: ", response.choices[0].message.content)
print("print: ", response.choices[0].finish_reason)