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

response = client.chat.completions.create(
    stream_options={"include_usage":True},
    model="deepseek-chat",
    messages=[
        {"role":"system","content":"你是一个简洁的编程助手"},
        {"role":"user","content":"用一句话解释什么是 JSON, 输出300字的解析"},
    ],
    stream=True,
)

usage= None
for chunk in response:
    choices = chunk.choices
    content = None
    if choices:
        content = choices[0].delta.content
    if chunk.usage:
        usage = chunk.usage
    if content:
        if first_token_time is None:
            first_token_time = time.time()
        print(chunk.choices[0].delta.content, end="", flush=True)
end_time = time.time()

print("")
print("TTFT：", first_token_time - start_time)
print("用时：", end_time - start_time)

print(
    f"输入Token: {usage.prompt_tokens}, "
    f"输出Token: {usage.completion_tokens}, "
    f"总计: {usage.total_tokens}"
)