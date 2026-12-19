import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# 1.初始化客户端
client = OpenAI(
    api_key = os.getenv("DEEPSEEK_API_KEY"),
    base_url = os.getenv("DEEPSEEK_BASE_URL"),
)

# 2.发起请求

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role":"system","content":"你是一个简洁的编程助手"},
        {"role":"user","content":"用一句话解释什么是 JSON"},
    ],
)

print(response.choices[0].message.content)

print(
    f"输入Token: {response.usage.prompt_tokens}, "
    f"输出Token: {response.usage.completion_tokens}, "
    f"总计: {response.usage.total_tokens}"
)