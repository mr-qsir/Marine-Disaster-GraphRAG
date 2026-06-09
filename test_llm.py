import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# 用 ChatOpenAI 模块，因为 DeepSeek 跟 OpenAI 的 API 兼容。
# 这样以后想换别的模型也方便，改下网址和密钥就行。

load_dotenv()

# 1. 配置 DeepSeek 的 API 密钥 (记得去 .env 里改哦)
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

# 2. 初始化大语言模型 (LLM)
llm = ChatOpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com",  # DeepSeek 的官方接口地址
    model="deepseek-chat",               # 使用 DeepSeek 对话模型
    temperature=0.3,                     # temperature 设 0.3，让回答更严谨，别瞎说
    max_tokens=1024
)

# 3. 构造一条测试问题
question = "你好！请扮演一名海洋防灾减灾专家，用简洁的一句话告诉我，什么是风暴潮？"
print(f"正在向 DeepSeek 提问: {question}")
print("-" * 50)

# 4. 调用模型并获取回答
try:
    response = llm.invoke(question)
    print("DeepSeek 回复：\n")
    print(response.content)
    print("\n" + "-" * 50)
    print("✅ 成功连上大模型！")
except Exception as e:
    print(f"❌ 出错了，看看是不是网络或者 API Key 有问题：\n{e}")
