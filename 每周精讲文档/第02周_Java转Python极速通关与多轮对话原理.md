# 第 02 周精讲：Java 转 Python 极速通关与多轮对话原理

> **学习周期**：2026-12-22（周一）— 2026-12-28（周日）  
> **本周唯一目标**：借你的 Java 底子，1 周吃透 Agent 开发真正用到的 Python 核心语法（绝不学多余内容），并彻底搞懂“多轮对话的真相”与“上下文窗口管理”。  
> **使用说明**：📱 上班手机看精讲 + 自测（15 分钟）｜💻 回家电脑敲代码（40~60 分钟）。

---

## 本周核心知识地图（每天只需要记住 1 句话）

- **周一**：Python = 去掉分号和大括号的极简 Java；记住 **4 空格缩进、`None`、`True/False`、f-string 和类型提示**。
- **周二**：大模型交互全靠 **`list`（列表）+ `dict`（字典）**，学会 `.append()`、切片 `[-5:]`、`.get()` 和 JSON 读写就够打天下。
- **周三**：Python 类里的 `self` 就是 Java 的 `this`，`__init__` 就是构造方法；学会把大模型调用封装成一个干净的类。
- **周四**：大模型本身是“**金鱼记忆**”（无状态），所谓多轮对话，全靠你本地代码每次把整段历史 `messages` 重新发过去！
- **周五**：聊太久会撑爆上下文还烧钱，必须学会两种短期记忆管理法：**滑动窗口截断** 和 **摘要压缩**。
- **周六**：综合实战——亲手写一个“能记住上下文、支持本地 JSON 存盘、带滑窗限制”的多轮命令行助手。
- **周日**：串联第 1 周 + 第 2 周综合防遗忘复盘。

---

## 周一（Day 1）：用 Java 思维 10 分钟学会 Python 基础语法

### 🎯 今日只要记住 1 句话
> **别把 Python 当成陌生语言背：把 `{}` 换成冒号加缩进，把 `null` 换成 `None`，把 `String.format` 换成 `f"..."`，你就已经会一半了。**

### 📱 上班手机精讲（12 分钟）

你干了 4 年 Java，学 Python **最怕两件事**：一是去看零基础 100 集视频（太浪费时间），二是写着写着混用 Java 习惯报错。记住下面这 **5 个差异点**，直接上手写就行：

#### 差异 1：用“冒号 + 4 个空格缩进”代替 `{}` 和 `;`
```java
// Java 写法
if (score >= 60) {
    System.out.println("及格");
} else {
    System.out.println("挂科");
}
```
```python
# Python 写法（行尾不要写分号，靠缩进决定谁属于谁）
if score >= 60:
    print("及格")
else:
    print("挂科")
```
*(提醒：Java 里 `else if` 在 Python 里缩写成了 **`elif`**；Java 的 `&& / || / !` 在 Python 里直接写英文单词 **`and / or / not`**，超好记！)*

#### 差异 2：空值和布尔值首字母大写
* Java `null` → Python **`None`**（判断空值推荐写 `if x is None:` 而不是 `==`）。
* Java `true / false` → Python **`True / False`**（首字母必须大写！）。

#### 差异 3：字符串拼接神器 `f-string`
Java 以前写 `"姓名:" + name + ", 年龄:" + age` 很烦，Python 只要在引号前加个 `f`，变量直接放 `{}` 里：
```python
model = "deepseek-chat"
tokens = 128
print(f"本次使用 {model}，共消耗 {tokens} 个 Token")
```

#### 差异 4：写上“类型注解”，找回 Java 的安全感！
Python 虽然不强制写变量类型，但做 Agent 工程时**强烈推荐写上类型注解**，不仅 IDE 会有自动补全，还能让你看着像 Java 一样清晰：
```python
def calculate_cost(tokens: int, price: float) -> float:
    return tokens * price
```
*(解释：`: int` 表示参数是整数，`-> float` 表示返回值是小数。)*

---

### 📝 摸鱼自测（找茬题：下面这段 Python 代码有 4 处 Java 习惯导致的错误，你能找出来吗？）
```python
def check_user(name: str, is_vip: bool):
    if (name != null && is_vip == true) {
        print("欢迎 VIP: " + name)
    }
```

---
<br>

**✅ 今日自测答案与解析**
4 处错误分别是：
1. `null` 错 → 应改为 **`None`**（且推荐写 `name is not None`）。
2. `&&` 错 → Python 逻辑与必须写英文单词 **`and`**。
3. `true` 错 → 应改为首字母大写的 **`True`**。
4. `{ }` 错 → Python 不用大括号，应改为行尾加冒号 **` : `** 并缩进 4 空格。

正确写法：
```python
def check_user(name: str, is_vip: bool) -> None:
    if name is not None and is_vip:
        print(f"欢迎 VIP: {name}")
```

---

### 💻 回家电脑实操（30 分钟）
新建 `F:\agent应用开发学习\实战代码\week02\day01_syntax.py`，亲手敲一遍：
1. 写一个带类型注解的函数 `estimate_cost(prompt_tokens: int, completion_tokens: int) -> float`，按 DeepSeek 单价估算一次请求的费用。
2. 用 `if / elif / else` 判断费用档位，并用 `f-string` 格式化打印（保留 4 位小数提示：`{cost:.4f}`）。

---

## 周二（Day 2）：Agent 开发最核心的两大容器 —— `list` 和 `dict`

### 🎯 今日只要记住 1 句话
> **调大模型发过去的 `messages`，本质就是一个装满 `dict`（字典）的 `list`（列表）；吃透这两个容器的 5 个常用操作，就能写 80% 的 Agent 代码。**

### 📱 上班手机精讲（15 分钟）

#### 1. `list`（列表） = Java 的 `ArrayList`
```python
messages = [
    {"role": "system", "content": "你是助手"},
    {"role": "user", "content": "你好"},
]
# 1. 追加一条新消息（类比 list.add）
messages.append({"role": "assistant", "content": "你好！有什么可以帮你？"})

# 2. 看一共有几条（类比 list.size()）
count = len(messages)

# 3. 切片：取最后 2 条消息！（Agent 截断聊天记录的神器！）
recent = messages[-2:]
```
**重点记住切片的直觉**：
* `messages[0]`：第 1 条（下标从 0 开始）。
* `messages[-1]`：倒数第 1 条（最后一条）。
* `messages[-4:]`：从倒数第 4 条一直取到末尾（也就是**最近 4 条**）。

#### 2. `dict`（字典） = Java 的 `HashMap` + JSON 对象
```python
user_info = {"name": "张三", "role": "Android", "years": 4}

# 危险取值：如果 key 不存在会直接抛 KeyError 崩溃！
# city = user_info["city"]

# 安全取值（强烈推荐，类比 Java 的 getOrDefault）
city = user_info.get("city", "未知城市")

# 修改或新增字段
user_info["target"] = "Agent研发"
```

#### 3. 列表/字典 ↔ JSON 字符串/文件互转（标准库 `json`）
比 Java 配 Gson/Jackson 简单 100 倍，Python 内置 `json` 模块直接搞定：
* **存进本地文件**：`json.dump(messages, f, ensure_ascii=False, indent=2)`
  *(踩坑必记：一定要加 `ensure_ascii=False`，否则中文全会变成 `\u4f60\u597d` 这种乱码！)*
* **从本地文件读回来**：`messages = json.load(f)`
* **转成字符串 / 字符串转回字典**：`json.dumps(...)` / `json.loads(...)`（多了个 `s` 代表 string）。

---

### 📝 摸鱼自测
1. 假如 `messages` 里现在有 10 条记录，第 0 条是 `system` 提示词，后面 9 条是聊天记录。怎么用一行 Python 代码拼出“保留 `system` + 只保留最近 4 条聊天记录”的新列表？
2. 为什么用 `json.dump` 保存中文聊天记录到文件时，一定要加 `ensure_ascii=False`？
3. 从字典 `data` 里取 `"error"` 字段，为什么推荐写 `data.get("error")` 而不是 `data["error"]`？

---
<br>

**✅ 今日自测答案与解析**
1. `new_messages = [messages[0]] + messages[-4:]`（注意 `[messages[0]]` 外面要套中括号变成单元素列表，列表才能和列表用 `+` 拼接！）。
2. 因为 Python 的 `json` 默认会把非英文字符转义成 `\uXXXX` Unicode 编码，加上 `ensure_ascii=False` 才能在文件里直接看到正常汉字。
3. 当 `"error"` 这个键不存在时，`data["error"]` 会直接抛 `KeyError` 让程序崩溃；而 `data.get("error")` 只会安全地返回 `None`（或你指定的默认值）。

---

### 💻 回家电脑实操（40 分钟）
新建 `day02_list_dict_json.py`：
1. 手动创建一个包含 1 条 `system` + 6 条对话的 `messages` 列表。
2. 写代码把它截断成“保留 `system` + 最近 2 条对话”，打印确认结果。
3. 把截断后的列表用 `with open("test_history.json", "w", encoding="utf-8") as f:` 存成 JSON 文件，打开文件肉眼确认中文没有乱码；然后再写代码把文件读回来打印！

---

## 周三（Day 3）：类封装（Class）与异常处理

### 🎯 今日只要记住 1 句话
> **Python 类里只有两个容易忘的写法：构造方法叫 `__init__`，每个成员方法的第一个参数必须写 `self`（它就是 Java 的 `this`）。**

### 📱 上班手机精讲（10 分钟）

看看 Java 类和 Python 类的直接对照，一眼就通：

```python
class DeepSeekBot:
    # 1. 构造方法（类比 Java 的 public DeepSeekBot(String systemPrompt)）
    def __init__(self, system_prompt: str) -> None:
        self.system_prompt = system_prompt   # self.xxx 就是成员变量
        self.total_tokens = 0

    # 2. 成员方法（定义时必须把 self 放第一位，调用时不用传 self！）
    def add_tokens(self, count: int) -> None:
        self.total_tokens += count

# 使用（Python 实例化对象不需要写 new 关键字！）
bot = DeepSeekBot("你是一名温和的面试官")
bot.add_tokens(150)
print(bot.total_tokens)
```

#### 异常处理对比（防调 API 时程序崩溃）
调大模型走的是公网 HTTP，超时、限流、断网是家常便饭。Python 用 `try / except / finally`：
```python
try:
    # 可能出错的网络请求
    response = client.chat.completions.create(...)
except Exception as e:
    # 捕获异常并打印原因，防止整个服务挂掉
    print(f"调用 DeepSeek 失败，原因: {e}")
```

---

### 📝 摸鱼自测
1. 在 Python 中创建一个 `DeepSeekBot` 对象，需要写 `new DeepSeekBot()` 吗？
2. 下面这段代码调用 `bot.say("你好")` 时会报错，你能一眼看出错在哪一行吗？
   ```python
   class Bot:
       def say(text: str):
           print(text)
   ```

---
<br>

**✅ 今日自测答案与解析**
1. **不需要写 `new`**！直接写 `DeepSeekBot()` 就行。
2. 错在 `def say(text: str):` 漏掉了第一个参数 **`self`**！调用 `bot.say("你好")` 时 Python 会自动把 `bot` 自己作为第 1 个参数传进去，导致参数数量不匹配报错。正确写法是 `def say(self, text: str):`。

---

### 💻 回家电脑实操（40 分钟）
新建 `day03_bot_class.py`：
把第 1 周调 DeepSeek 的代码封装成一个 `SimpleBot` 类：
* `__init__(self, system_prompt: str)`：内部初始化 `OpenAI` 客户端、保存 `system_prompt`、初始化 `self.total_tokens = 0`。
* `ask(self, question: str) -> str`：发单次请求、捕获异常、累加 `usage.total_tokens` 并返回回答文本。
* 在文件底部实例化 `bot = SimpleBot(...)`，连续调用两次 `bot.ask(...)` 并打印累计 Token。

---

## 周四（Day 4）：揭秘多轮对话的真相 —— “金鱼记忆”

### 🎯 今日只要记住 1 句话
> **大模型服务器是“无状态”的，根本记不住你上句话说了啥；多轮对话的全部秘密，就是你的代码维护一个 `messages` 列表，每轮聊天都把整部聊天史重新发给它！**

### 📱 上班手机精讲（15 分钟）

很多新人第一次调 API 时会纳闷：“我先发了一句‘我叫小明’，再发一句‘我叫什么？’，它怎么说不知道？”

画一张图你就永远忘不了了：

```text
第 1 轮发送给 DeepSeek：
  [
    {"role": "system", "content": "你是助手"},
    {"role": "user",   "content": "我叫小明"}
  ]
  ---> DeepSeek 回复："你好小明！"

第 2 轮发送给 DeepSeek（必须把第 1 轮的问和答都带上！）：
  [
    {"role": "system",    "content": "你是助手"},
    {"role": "user",      "content": "我叫小明"},
    {"role": "assistant", "content": "你好小明！"},
    {"role": "user",      "content": "我叫什么？"}
  ]
  ---> DeepSeek 看完整个数组，回复："你叫小明呀！"
```

#### 搞懂这个真相后，你立刻就懂了 3 个面试高频问题：
1. **为什么聊天轮数越多，消耗的 Token 越贵？**  
   因为第 10 轮的时候，前 9 轮的所有问答又被重新发送了一遍！Token 消耗是按等差数列累加的（1 + 2 + 3 + ... + 10）。
2. **为什么 DeepSeek API 便宜很多？（了解“上下文缓存 Context Caching”）**  
   因为每轮发过去的前半截 `messages` 和上一轮一模一样！DeepSeek 服务端会自动缓存重复的前缀（命中缓存的 Token 价格暴降），所以**千万不要每次请求都随便改动 `system` 提示词的前半截**，否则缓存就失效了！
3. **Agent 的“短期记忆”本质是什么？**  
   说白了，最基础的短期记忆就是你程序内存里（或数据库里）存着的那份 `messages` 列表！

---

### 📝 摸鱼自测
1. 如果在第 1 轮聊完后，你只把 `user` 的问题追加进了 `messages`，忘了把模型回复的 `assistant` 消息追加进去，会发生什么？
2. 为什么在设计 Agent 的 `system` 提示词时，如果里面放了“当前精确到秒的时间”，会导致上下文缓存（Context Caching）命中率下降？

---
<br>

**✅ 今日自测答案与解析**
1. 模型在下一次请求时，只能看到用户自言自语了一堆问题，完全不知道自己之前回答过什么，对话上下文会错乱、重复回答甚至答非所问。
2. 因为前缀缓存要求**从头开始的文本完全一字不差**才能命中缓存。如果在 `system` 开头放了每秒都在变的当前时间，每次请求前缀都不一样，缓存就会次次失效、多花钱！（工程技巧：动态变化的信息要放进最新的 `user` 消息里，或者放在 `system` 末尾）。

---

### 💻 回家电脑实操（45 分钟）
新建 `day04_multi_turn.py`，升级周三的 `SimpleBot` 为 `ChatBot`：
1. 在 `__init__` 里初始化 `self.messages = [{"role": "system", "content": system_prompt}]`。
2. 写一个 `chat(self, user_input: str)` 方法：
   * 先把 `{"role": "user", "content": user_input}` `append` 进 `self.messages`。
   * 把整个 `self.messages` 发给 DeepSeek（流式输出，顺便用变量 `full_reply = ""` 把每个 `chunk` 拼起来！）。
   * 流式结束后，把 `{"role": "assistant", "content": full_reply}` `append` 进 `self.messages`。
3. 写一个 `while True:` 循环测试：先告诉它“我干了 4 年 Android，正在转 Agent”，下一句问它“我之前干啥的？”，确认它答得上来！

---

## 周五（Day 5）：上下文超长怎么办？—— 短期记忆管理策略

### 🎯 今日只要记住 1 句话
> **不能无脑把 100 轮历史全塞进 `messages`；工程上最常用的两种短期记忆解法是“滑动窗口（丢掉太老的）”和“摘要压缩（把老对话总结成一段话）”。**

### 📱 上班手机精讲（12 分钟）

如果用户跟你的 Agent 聊了一整天（200 轮），无脑把 200 轮全发给模型，会出 3 个严重事故：
1. **直接报错**：超过模型的最大上下文窗口（Context Window）上限。
2. **钱包爆炸 & 速度变慢**：每次请求要读几万字历史，延迟暴涨、费用暴涨。
3. **注意力分散（Lost in the Middle）**：这是大模型著名毛病——上下文太长时，模型只记得最开头（`system`）和最末尾（最近几句），中间塞的信息经常视而不见！

#### 两种实战解法（面试必考！）

| 策略 | 大白话做法 | 优点 | 缺点 |
| :--- | :--- | :--- | :--- |
| **1. 滑动窗口（Sliding Window）** | 永远保留第 0 条 `system`，再加上最近 `N` 轮对话（如最近 6~10 条消息），更老的直接丢弃 | **实现最简单**（一行切片代码）、零额外成本、响应快 | 超过窗口前的早期信息会彻底忘掉 |
| **2. 摘要压缩（Summary）** | 当历史超过 10 轮时，偷偷调一次便宜模型把前 8 轮浓缩成 150 字“前情提要”，塞进 `system` 或首条消息，再删掉那 8 轮原文 | 聊再久也能记住早期关键背景 | 会多花 1 次总结调用的耗时和费用，且总结可能丢失细节 |

*(进阶预告：等以后第 3~4 阶段学完 RAG，我们会再加第 3 招——**长期记忆**：把用户的个人画像、偏好存进数据库，需要时再检索出来！)*

#### 滑动窗口的一个小细节（避坑！）
千万不要粗暴地只保留奇数条导致第一条历史变成 `assistant` 而不是 `user`！
好习惯是按**“轮数”**保留：1 轮 = 1 条 `user` + 1 条 `assistant` = 2 条消息。所以保留最近 `max_turns = 5` 轮，就是保留最近 `max_turns * 2 = 10` 条历史消息！

---

### 📝 摸鱼自测
1. 什么是大模型上下文的 **Lost in the Middle** 现象？
2. 滑动窗口截断历史时，为什么要特意把 `messages[0]` 单独留下来，不能一起切掉？
3. 如果想保留最近 3 轮完整对话（不含 `system`），切片应该取最后几条消息？

---
<br>

**✅ 今日自测答案与解析**
1. 当输入给模型的上下文非常长时，模型对开头和结尾的信息记得很牢，但容易忽略、遗忘夹在正中间的内容。
2. 因为 `messages[0]` 是 `system` 系统提示词（定义了 AI 的身份和所有硬性规矩），切掉了 AI 就会“失忆忘本”。
3. 1 轮 = `user` + `assistant` 共 2 条，所以最近 3 轮应取最后 **`6` 条**（即 `history[-6:]`）。

---

### 💻 回家电脑实操（35 分钟）
给周四写的 `ChatBot` 加上滑动窗口功能：
1. 在 `__init__` 增加参数 `max_turns: int = 3`（为了方便测试，先故意设成只记最近 3 轮）。
2. 在发请求前写一个辅助方法 `_build_request_messages(self)`，返回 `[self.messages[0]] + self.messages[1:][-(self.max_turns * 2):]`。
3. 动手测试：第 1 轮告诉它你的秘密数字“8848”，然后随便闲聊 3 轮别的话题，第 5 轮再问它“我的秘密数字是多少”，亲眼验证它超过滑窗后真的“忘掉了”！

---

## 周六（Day 6）：本周里程碑实战 ——《带记忆与存档的 CLI 智能助手》

### 💻 回家电脑实操（60 分钟）
把第 1 周 + 第 2 周的所有本领融会贯通，写出一个像模像样的小工具：`F:\agent应用开发学习\实战代码\week02\week02_cli_assistant.py`。

**核心功能清单：**
1. 使用类 `ChatAssistant` 封装所有逻辑（`.env` 读取 Key、流式输出、异常处理）。
2. **滑动窗口控制**：默认只带最近 5 轮对话发给 DeepSeek，防止超长。
3. **持久化本地存盘**：
   * 每次聊完一轮自动把完整 `messages` 保存到 `chat_history.json`（记得 `ensure_ascii=False`！）。
   * 下次重新运行脚本时，如果发现存在 `chat_history.json`，自动加载上次的对话记录继续聊！
4. **支持 3 个斜杠控制指令**（这是明确的用户命令协议）：
   * `/clear`：清空记忆（重置 `messages` 只剩 `system`，并更新本地 JSON）。
   * `/stats`：打印当前历史总消息条数、实际发给模型的窗口条数。
   * `/quit`：优雅保存并退出程序。
5. 提交到 GitHub！

> 写完后回家发给我：`第 2 周里程碑 week02_cli_assistant.py 写完了！帮我做 Code Review，并出 2 道针对我代码的追问！`

---

## 周日（Day 7）：第 1+2 周串联防遗忘总复盘（20 分钟）

> **防遗忘秘诀**：不只复习第 2 周，还要顺手捞 2 题第 1 周的，彻底打断遗忘曲线！

### 🧠 闭卷自测 6 题
1. *(复习第 1 周)* 流式调用时，为什么必须判断 `if chunk.choices[0].delta.content:` 才打印？
2. *(复习第 1 周)* 做 Agent 意图判断时，`temperature` 应该调高还是调低？为什么？
3. *(第 2 周)* 用 `list` 切片写出：保留第 0 条 `system`，外加最近 4 轮（8 条）对话记录。
4. *(第 2 周)* 为什么说大模型本身没有记忆？多轮对话在底层是怎么实现的？
5. *(第 2 周)* 聊天轮数太多时会带来哪 3 个问题？滑动窗口和摘要压缩各自有什么优缺点？
6. *(第 2 周)* 为什么用 `json.dump` 写中文文件时要加 `ensure_ascii=False`？从字典取值为什么推荐 `.get()`？

### ✅ 打卡记录
- [ ] 周一：掌握 Java→Python 5 大语法差异 + 跑通练手脚本
- [ ] 周二：吃透 `list`/`dict`/切片/`json` 读写
- [ ] 周三：写出第一个 `SimpleBot` 类封装
- [ ] 周四：理解“金鱼记忆”真相 + 跑通多轮对话
- [ ] 周五：给多轮对话加上滑动窗口 + 亲眼验证截断效果
- [ ] 周六：独立完成带本地存档的 CLI 助手并提交 Git
- [ ] 周日：完成 6 题闭卷复盘，并让我为你生成**第 3~4 周精讲文档**！
