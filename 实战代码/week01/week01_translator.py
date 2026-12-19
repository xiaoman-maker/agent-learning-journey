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

# 2.发起请求

SYSTEM_PROMPT = (
    "你是一名专业的技术翻译助手。"
    "如果用户输入英文，翻译成地道流畅的中文技术表达；"
    "如果用户输入中文，翻译成自然专业的英文（适合代码注释或技术文档）。"
    "只输出翻译结果，不要多余解释。"
)

print("=== 中英技术翻译助手（输入 q 退出）===")

while True:
    text = input("\n请输入要翻译的内容：").strip()
    if not text:
        continue
    if text.lower() == "q":
        print("拜拜！")
        break

    try:
        start_time = time.time()
        response = client.chat.completions.create(
            stream=True,
            stream_options={"include_usage":True},
            model="deepseek-chat",
            messages=[
                {"role":"system","content":SYSTEM_PROMPT},
                {"role":"user","content":text},
            ],
            temperature=0.2,
        )
    
        first_token_time = None
        usage = None
        for chunk in response:
            content = None
            if chunk.choices:
                content = chunk.choices[0].delta.content
            
            if chunk.usage:
                usage = chunk.usage

            if content:
                print(content, end="", flush=True)
                if first_token_time is None:
                    first_token_time = time.time()
        print("")
        print("首字延迟： ", first_token_time - start_time)
        print("总耗时 ", time.time() - start_time)
        print(
            f"输入Token: {usage.prompt_tokens}, "
            f"输出Token: {usage.completion_tokens}, "
            f"总计: {usage.total_tokens}"
        )
    except Exception as e:
        print("异常： ", e)