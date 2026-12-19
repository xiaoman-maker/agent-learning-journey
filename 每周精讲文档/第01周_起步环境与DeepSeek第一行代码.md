# 第 01 周精讲：起步环境与 DeepSeek 第一行代码

> **学习周期**：2026-12-15（周一）— 2026-12-21（周日）  
> **本周唯一目标**：配好电脑上的专属开发环境，彻底搞懂“代码调大模型”是怎么回事，亲手写出并跑通你的第 1 个 DeepSeek 流式对话脚本。  
> **使用说明**：每天拆成两部分——**📱 上班手机看（15 分钟，纯概念+自测）** 和 **💻 回家电脑敲（30~45 分钟，动手实操）**。完全不需要带电脑去公司，也不需要死记硬背！

---

## 本周核心知识地图（每天只需要记住 1 句话）

- **周一**：网页版 DeepSeek 是“成品 App”，API 才是给程序员调的“后端接口”；DeepSeek 兼容 OpenAI 协议，换个 `base_url` 就能调。
- **周二**：虚拟环境 `.venv` = 项目专属的 Gradle 依赖隔离盒；`.env` = Android 的 `local.properties`，API Key 绝不能写死在代码里。
- **周三**：调大模型本质就是发一次 POST JSON，重点看 `messages`（输入）、`content`（输出）和 `usage`（花了多少 Token）。
- **周四**：流式输出（`stream=True`）是为了降低首字延迟（TTFT），让回答像打字机一样逐字蹦出来，用户不会干等。
- **周五**：`system` 定规矩、`temperature` 控发散度（写 Agent 决策/JSON 时设为 `0`）、`max_tokens` 防话痨烧钱。
- **周六**：把本周零散代码组装成一个完整的命令行工具，并提交到 GitHub。
- **周日**：闭卷复盘 + 自我测验，把知识刻进长期记忆。

---

## 周一（Day 1）：思维切换 —— 从“许愿用户”变成“API 开发者”

### 🎯 今日只要记住 1 句话
> **调用 DeepSeek API，本质上跟你在 Android 里用 Retrofit 调公司后端接口一模一样——只是这次后端住着一个大模型。**

### 📱 上班手机精讲（10 分钟）

#### 1. 网页聊天 vs 写代码调 API，区别在哪？
以前你在网页或 App 里问 DeepSeek 写代码，那叫**“终端用户”**，你只能手动复制粘贴，没法让它自动读你公司数据库、自动发邮件、自动查报错日志。

做 **Agent 开发**，就是你写一段程序当“中间大脑”：
```text
你的用户 <---> 你的程序（Agent，管流程、调工具、管记忆） <---> DeepSeek API（只负责思考和生成文字）
```
记住这个分工：**大模型只管“动脑子”，你的代码负责“长手脚”。**

#### 2. 为什么调 DeepSeek，装的却是 `openai` 这个库？
这是新手最容易懵的地方，用你熟悉的手机充电口来类比就秒懂了：
* OpenAI 最早推出大模型 API，定了一套请求格式（就像手机界统一用 **Type-C 接口**）。
* 后来 DeepSeek、通义千问、硅基流动等国产平台为了方便开发者，**全部兼容 OpenAI 的接口格式**。
* 所以你只需要装一个官方的 `openai` Python 库，初始化时把请求地址（`base_url`）改成 DeepSeek 的地址 `https://api.deepseek.com`，就能直接调 DeepSeek！以后想换别家模型，改两行配置就行，代码几乎不用动。

#### 3. DeepSeek 常用的两个模型名
* `deepseek-chat`：通用对话模型（速度快、便宜、支持函数调用与 JSON 输出）—— **我们 90% 的开发练习用这个！**
* `deepseek-reasoner`：深度思考推理模型（像 R1 那样会先输出思考过程 `reasoning_content`，速度慢一点，适合复杂推理）。

---

### 📝 摸鱼自测（先在脑子里答，再往下划看答案）
1. 为什么我们要装 `openai` 的 Python 库去调 DeepSeek，而不是非要找一个叫 `deepseek` 的库？
2. 在一个 Agent 系统里，如果用户想“查一下昨天的订单并发送邮件”，查订单和发邮件这件事是 DeepSeek 服务器直接去干的，还是你的代码去干的？

---
<br>

**✅ 今日自测答案与解析**
1. 因为 OpenAI 的 API 接口格式已经成为行业通用标准，DeepSeek 完全兼容这套协议。用 `openai` SDK 只要把 `base_url` 指向 `https://api.deepseek.com`，既稳定又方便日后无缝切换其他模型。
2. 是**你的代码**去干的！DeepSeek 服务器连不到你的电脑、更连不到你公司的内网数据库。大模型只负责理解用户意图、决定“该调哪个工具”，真正动手执行的是你写的代码。

---

### 💻 回家电脑实操（15 分钟）
> 今晚先不写业务逻辑，只做一件事：**把专属虚拟环境建起来！**

1. 回家打开对话，给我发这句话，我会在旁边看着你一步步执行：
   > `今天做第 1 周周一作业，带我在 F:\agent应用开发学习 里建好 .venv 虚拟环境并安装 openai 和 python-dotenv。`
2. 提前看一眼回家会用到的 3 条核心命令（不用背，看懂意思就行）：
   * 创建隔离环境：`python.exe -m venv F:\agent应用开发学习\.venv`
   * 激活环境（PowerShell）：`F:\agent应用开发学习\.venv\Scripts\Activate.ps1`（命令行开头出现 `(.venv)` 就成功了！）
   * 安装依赖包：`pip install openai python-dotenv`

---

## 周二（Day 2）：安全铁律与工程隔离 —— `.venv` 和 `.env`

### 🎯 今日只要记住 1 句话
> **`.venv` 用来隔离不同项目的依赖包，`.env` 用来藏 API Key；凡是写死 Key 并提交到 GitHub 的，10 分钟内就会被黑客脚本盗刷光余额。**

### 📱 上班手机精讲（10 分钟）

#### 1. 为什么 Python 动不动就要建虚拟环境（`.venv`）？
在 Android 里，每个项目有自己的 `build.gradle`，项目 A 用 OkHttp 3，项目 B 用 OkHttp 4，互不干扰。

但 Python 默认把所有用 `pip install` 装的包都丢进电脑的一个“全局大杂烩文件夹”。如果项目 A 需要 `openai 1.0`，项目 B 需要 `openai 2.0`，就会互相打架崩溃。

**解决办法**：在你的学习文件夹里建一个 `.venv` 文件夹，里面放着一份只属于这个项目的 Python 副本和依赖包。以后你在 VS Code / 终端里选中这个 `.venv`，就不会影响你电脑上其他项目（比如 `MyWorld`）。

#### 2. 怎么安全存放你的 DeepSeek API Key？
在 Android 里，你不会把签名密码直接写死在 `MainActivity.java` 里提交到 Git，而是放在 `local.properties` 里，并把它加到 `.gitignore`。

Python 里的标准做法完全一样，叫 **`.env` 文件**：
1. 在项目根目录新建一个纯文本文件，名字就叫 `.env`（前面有个点）：
   ```ini
   DEEPSEEK_API_KEY=sk-你自己的真实Key
   DEEPSEEK_BASE_URL=https://api.deepseek.com
   ```
2. 在 `.gitignore` 文件里写上 `.env` 和 `.venv/`，这样 Git 提交时会自动忽略它们，**永远不会泄露 Key**。
3. 在代码里用 `python-dotenv` 这个小工具，把 `.env` 里的内容自动加载成环境变量，再用 `os.getenv("DEEPSEEK_API_KEY")` 读出来。

---

### 📝 摸鱼自测
1. 如果你把 API Key 直接写在了 `main.py` 里，会有什么风险？正确做法是什么？
2. 命令行提示符前面多了一个 `(.venv)` 代表什么意思？

---
<br>

**✅ 今日自测答案与解析**
1. 一旦你把代码推到 GitHub（哪怕过一会儿删掉，Git 历史里还有！），全网有自动扫描爬虫会在几分钟内抓走你的 Key 并盗刷余额。正确做法是写进 `.env` 文件，用 `python-dotenv` 读取，并把 `.env` 加入 `.gitignore`。
2. 代表当前终端已经**激活了虚拟环境**，接下来你执行的 `python` 和 `pip` 命令，用的全都是当前项目 `.venv` 里的隔离环境，安全且不会污染系统。

---

### 💻 回家电脑实操（20 分钟）
1. 在 `F:\agent应用开发学习\实战代码\week01` 下新建 3 个文件：
   * `.env`（填上你自己的 DeepSeek Key）
   * `.gitignore`（写入 `.env`、`.venv/`、`__pycache__/`）
   * `day02_check_env.py`
2. 自己照着下面的思路写 `day02_check_env.py`（不要直接复制完就算，自己手敲这 8 行感受一下 Python 语法）：
   ```python
   import os
   from dotenv import load_dotenv

   # 1. 加载同目录或上级目录的 .env 文件
   load_dotenv()

   # 2. 读取环境变量（类比 Java 的 System.getenv）
   api_key = os.getenv("DEEPSEEK_API_KEY")

   # 3. 检查是否读取成功（注意：绝不完整打印 Key，只打印前 6 位！）
   if api_key:
       print("读取成功！Key 前缀为:", api_key[:6] + "****")
   else:
       print("读取失败，请检查 .env 文件路径和变量名！")
   ```
3. 运行它，看到 `读取成功！Key 前缀为: sk-xxx****` 即通关！

---

## 周三（Day 3）：解剖第一次大模型请求与 Token 账单

### 🎯 今日只要记住 1 句话
> **调大模型的核心数据结构就一个：`messages` 数组；返回结果的文字在 `response.choices[0].message.content`，费用看 `response.usage`。**

### 📱 上班手机精讲（15 分钟）

#### 1. 一次 API 请求里，最核心的 2 个入参
当你调用 `client.chat.completions.create(...)` 时，其实底层就是在向 DeepSeek 发一个 JSON 请求体：
```json
{
  "model": "deepseek-chat",
  "messages": [
    {"role": "system", "content": "你是一个简洁的编程助手"},
    {"role": "user", "content": "用一句话解释什么是 JSON"}
  ]
}
```
看这个 `messages` 数组——在 Java 里它就是 `List<Map<String, String>>`！每条消息都有 `role`（谁说的）和 `content`（说了啥）：
* `system`：系统提示词（幕后导演给 AI 下的死命令，用户看不到）。
* `user`：用户输入的话。
* `assistant`：大模型之前回复过的话（明天后天做多轮对话就会用到它）。

#### 2. DeepSeek 返回的 JSON 长什么样？
简化后核心字段只有两块：
```json
{
  "choices": [
    {
      "message": {
        "role": "assistant",
        "content": "JSON 是一种轻量级的数据交换格式..."
      }
    }
  ],
  "usage": {
    "prompt_tokens": 25,
    "completion_tokens": 42,
    "total_tokens": 67
  }
}
```
* **为什么 `choices` 是个数组？** 因为理论上可以让模型一次生成多个候选回答（默认只生成 1 个，所以几乎永远取下标 `[0]`）。
* **什么是 Token？** 大模型不认识“汉字”或“单词”，它把文本切成小碎片来算钱，这个碎片叫 **Token**。
  * 粗略记法：**1 个中文字 ≈ 0.6 ~ 1.5 个 Token**，**1 个英文单词 ≈ 1.3 个 Token**。
  * `prompt_tokens`：你发给它的输入花了多少 Token（包含 `system` + 历史聊天 + 当前问题）。
  * `completion_tokens`：它生成回答花了多少 Token（通常输出单价高于输入单价）。

---

### 📝 摸鱼自测
1. 为什么取出大模型的回复文字时，代码写的是 `response.choices[0].message.content`，中间要带个 `[0]`？
2. `prompt_tokens` 和 `completion_tokens` 分别指什么？为什么给大模型贴了一篇 5000 字的文章让它只回答“是”或“否”，依然会花掉不少 Token？

---
<br>

**✅ 今日自测答案与解析**
1. 因为接口支持参数 `n` 一次让模型生成多条候选回复，返回结果放在列表 `choices` 里；默认只生成 1 条，所以取第 0 个元素 `choices[0]`。
2. `prompt_tokens` 是你发过去的输入长度，`completion_tokens` 是模型生成的输出长度。即使模型只回答了 1 个字，你发过去的 5000 字文章全算在 `prompt_tokens` 里，照样计费。

---

### 💻 回家电脑实操（35 分钟）
新建 `F:\agent应用开发学习\实战代码\week01\day03_hello_deepseek.py`，**自己手动补全 TODO 部分**（遇到卡壳随时问我，不要直接让我一键生成！）：

```python
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# 1. 初始化客户端（就像 Android 里初始化 Retrofit 实例）
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

# 2. 发起请求
# TODO: 调用 client.chat.completions.create(...)
#   - model 填 "deepseek-chat"
#   - messages 里放一条 system 消息和一条 user 消息（比如让它用大白话解释什么是 HTTP）
response = ...

# 3. 打印回复内容
# TODO: 打印 response.choices[0].message.content

# 4. 打印 Token 消耗
# TODO: 打印 prompt_tokens、completion_tokens 和 total_tokens
```

**通关标准**：终端能正常打印出 DeepSeek 的回答，并在最后一行打印出类似 `输入Token: 28, 输出Token: 115, 总计: 143`。

---

## 周四（Day 4）：流式输出（Streaming）—— 告别傻等 15 秒

### 🎯 今日只要记住 1 句话
> **加上 `stream=True`，接口就从“等整段菜全炒完一起端上来”变成“边炒边上”，极大降低用户感知的等待时间（首字延迟 TTFT）。**

### 📱 上班手机精讲（10 分钟）

#### 1. 什么是 TTFT（面试高频词！）？
先记一个以后面试装专业必用的缩写：**TTFT = Time To First Token（首字延迟）**，也就是“用户按下发送键，到屏幕上蹦出第一个字所花的时间”。
* **非流式（`stream=False`，默认）**：假如模型要写 500 字，耗时 12 秒，你的程序就会卡在请求那里整整 12 秒不动，然后啪一下吐出 500 字。用户体验极差，以为卡死了！
* **流式（`stream=True`）**：底层用的是 **SSE（Server-Sent Events）** 协议，服务器保持 HTTP 连接不断开，每生成 1~2 个字就立刻推一个小包裹（`chunk`）回来。用户不到 1 秒就能看到第一个字，心理上觉得快了 10 倍！

#### 2. 流式代码和普通代码到底差哪两行？
对比一下，你会发现超级简单：
* **普通模式**：一次性拿到 `response`，读 `response.choices[0].message.content`。
* **流式模式**：
  1. 请求时多传一个参数：`stream=True`。
  2. 返回的不再是完整结果，而是一个**可以 `for` 循环遍历的数据流**！
  3. 每次循环拿到一个小碎片 `chunk`，文字藏在 **`chunk.choices[0].delta.content`** 里！
     *(注意看区别：普通模式是 `.message.content`，流式模式是 **`.delta.content`**，delta 就是“增量碎片”的意思！)*

#### 3. 一个新手必踩的小坑
流式返回的第一个或最后一个 `chunk` 里，`delta.content` 可能是 `None`（空值，比如结束标志包）。所以打印前一定要加一句判断：
```python
content = chunk.choices[0].delta.content
if content:
    print(content, end="", flush=True)
```
* `end=""`：告诉 Python 打印完这个碎片**不要换行**（默认 `print` 每次都换行，不加这个字会竖着排！）。
* `flush=True`：立刻把字刷到屏幕上，不要攒在缓冲区里。

---

### 📝 摸鱼自测
1. 什么是 **TTFT**？为什么做 AI 应用几乎都要用流式输出？
2. 普通调用取文字是 `message.content`，流式调用取每个小碎片文字的字段叫什么？为什么打印前要先判断 `if content:`？

---
<br>

**✅ 今日自测答案与解析**
1. TTFT 是首字延迟（Time To First Token）。大模型生成长文本需要十几秒，非流式会让界面长时间假死；流式能让用户 1 秒内看到第一个字，大幅提升交互体验。
2. 叫 **`delta.content`**（delta 表示增量）。因为流式数据的开头或结尾数据包里可能只带元数据（角色信息或结束原因），`delta.content` 为 `None`，不判空直接拼接字符串会报 `TypeError` 崩溃。

---

### 💻 回家电脑实操（35 分钟）
复制周三的文件改名为 `day04_stream_chat.py`：
1. 加上 `stream=True`，提问一个字数稍长的问题（比如“用 300 字给我讲讲 Android 的 Handler 机制”）。
2. 用 `for chunk in response:` 逐字打印，肉眼感受打字机效果。
3. **思考挑战（选做）**：在流式循环里顺便用 `time.time()` 算一下这次请求的 **TTFT（收到第一个非空字符耗时几秒）** 和 **总耗时**，打印出来！

---

## 周五（Day 5）：掌控 AI 脾气的三个旋钮

### 🎯 今日只要记住 1 句话
> **`system` 决定“它是谁、必须遵守什么规矩”，`temperature` 决定“它有多稳重还是多发散”，`max_tokens` 给回答长度兜底。**

### 📱 上班手机精讲（12 分钟）

很多同学做“许愿式编程”时，觉得 AI 时灵时不灵，全靠玄学。其实在代码里，有三个最基础的“方向盘”能大幅提升可控性：

#### 1. `system` 提示词（定角色、定格式、定禁区）
别把所有要求都堆在 `user` 里。好的工程习惯是把**固定规则**放进 `system`，把**每次变化的业务数据**放进 `user`。
例如：
* `system`：“你是一名资深 Java 面试官。只用中文回答，每次回答不超过 3 条要点，严禁编造不存在的 API，不知道就直接回复‘不确定’。”
* `user`：“请解释 HashMap 的扩容机制。”

#### 2. `temperature`（温度参数，范围 `0.0` ~ `2.0`）
> **大白话理解**：大模型每次生成下一个字时，其实都在算概率（比如“今天天气真___”，好=70%，热=20%，离谱=1%）。
* **`temperature = 0.0`（最冷静、最死板）**：每次几乎都挑概率最高的那个字。同样的输入跑 10 次，结果高度一致！
  * **适用场景**：**Agent 工具调用、意图判断、代码生成、输出 JSON 数据、知识库问答**。
* **`temperature = 1.0 ~ 1.3`（更有创意、更随机）**：低概率的词也有机会被抽中，每次结果都不一样。
  * **适用场景**：写广告文案、头脑风暴、起名字、闲聊陪玩。
* *(避坑：千万不要设到 2.0，模型会开始说胡话吐乱码！)*

#### 3. `max_tokens`（最大输出长度限制）
限制模型**这一次回答最多吐出多少个 Token**。
* 作用：防止模型啰嗦写几千字浪费钱和接口超时。
* 坑点：如果设太小（比如只设 50），模型说到一半会像被捂住嘴一样直接截断（此时 `finish_reason` 会变成 `"length"` 而不是正常的 `"stop"`）。

---

### 📝 摸鱼自测
1. 如果你正在开发一个电商售后 Agent，需要大模型判断“用户的这句话是想查物流、想退款还是想找人工”，`temperature` 应该设为多少？为什么？
2. 为什么工程上习惯把“回答规则和人设”放在 `system` 消息，把用户输入放在 `user` 消息？

---
<br>

**✅ 今日自测答案与解析**
1. 应该设为 **`0.0`（或极低值如 `0.1`）**。因为分类/路由任务要求结果稳定、确定、可复现，不能让模型发挥创意乱分类。
2. 第一，`system` 拥有更高的指令遵循权重；第二，便于把“系统规则（固定模板）”和“用户输入（动态数据）”解耦，也更有利于防御简单的 Prompt 注入攻击。

---

### 💻 回家电脑实操（35 分钟）
新建 `day05_params_lab.py`，做 2 个肉眼可见的对照实验：
1. **温度对比实验**：问同一个稍微开放的问题（如“给一款记账 Android App 起 3 个名字”）：
   * 用 `for i in range(3):` 连续跑 3 次 `temperature=0.0`，观察 3 次结果是不是几乎一样。
   * 再改 `temperature=1.3` 连续跑 3 次，观察每次是不是脑洞大开都不一样。
2. **截断观察实验**：故意把 `max_tokens=20`，观察输出是不是被硬生生截断，并打印 `response.choices[0].finish_reason`，看看它是不是变成了 `"length"`。

---

## 周六（Day 6）：本周综合小实战 + GitHub 第一次打卡

### 💻 回家电脑实操（60 分钟）
把周一到周五学的东西揉在一起，亲手写一个真正能拿来日常用的小工具：`week01_translator.py`——**《命令行版“中英技术文档互译 & 润色助手”》**。

**需求清单（一步步自己实现，写完发给我做 Code Review！）：**
1. 从 `.env` 安全读取 DeepSeek API Key。
2. 写好一段高质量的 `system` 提示词：如果输入的是英文就翻译成地道中文技术术语；如果输入的是中文就翻译成自然英文注释/Commit 信息，且不输出多余废话。
3. 使用 `temperature=0.2`。
4. 用 `while True:` 循环等待用户在终端输入文本（使用 `text = input("请输入要翻译的内容(输入 q 退出): ")`），如果输入 `q` 就 `break` 退出。
5. 使用 `stream=True` 流式打印翻译结果。
6. 加上 `try ... except Exception as e:`，如果网络断开或报错，打印友好提示而不让程序直接崩掉。
7. **Git 提交**：在 `F:\agent应用开发学习` 初始化 Git 仓库，确认 `git status` 里**没有 `.env` 和 `.venv`**，然后 `git commit` 提交你的第一周战果！

> 回家写完代码后，直接发给我：`我写完第 1 周综合实战 week01_translator.py 了，帮我 Code Review 一下，顺便考我 2 个问题！`

---

## 周日（Day 7）：第 1 周防遗忘总复盘（20 分钟）

> **今天不学任何新东西！** 只要能不看上面内容，用大白话回答出下面 5 道题，第 1 周就算彻底过关（记不住的直接翻回去看 2 分钟，再闭眼说一遍）：

### 🧠 闭卷自测 5 题
1. 为什么调 DeepSeek 却装 `openai` 的 SDK？需要改哪个参数？
2. `.venv` 和 `.env` 名字很像，它们分别解决什么问题？为什么都要写进 `.gitignore`？
3. `messages` 里的 `system`、`user`、`assistant` 三种角色分别代表谁？
4. 流式输出解决了什么痛点？代码上要改哪两个地方？（提示：请求参数 + 取值字段）
5. 做 Agent 开发时，为什么通常把 `temperature` 设成 `0`？

### ✅ 打卡记录
- [x] 周一：理解 API 思维 + 建好 `.venv`（2026-12-15 已通关）
- [x] 周二：配好 `.env` + 跑通安全读取脚本（2026-12-15 已通关）
- [x] 周三：跑通第一次 DeepSeek 请求 + 打印 Token（2026-12-15 已通关）
- [x] 周四：跑通流式打字机输出 + 理解 TTFT（2026-12-16 已通关）
- [x] 周五：完成 `temperature` 和 `max_tokens` 对照实验（2026-12-17 已通关）
- [ ] 周六：独立完成翻译助手并完成 Git 首次提交
- [ ] 周日：完成闭卷 5 题复盘并找 AI 导师更新总进度
