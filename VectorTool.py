import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool
# 导入 LCEL 的核心组件，用来替换掉老旧的 chains，避免报错
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# 1. 初始化模型与全局配置
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
CHROMA_PERSIST_DIR = "./chroma_db"

llm = ChatOpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com",
    model="deepseek-chat",
    temperature=0.1
)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# 搞一个 RAG 问答的 Prompt
system_prompt = (
    "你是一个专业的海洋减灾助手。请严格使用以下检索到的上下文来回答用户的问题。\n"
    "【极其重要】：如果上下文中提到了特定的年份规定、具体指南或原话（例如2026年新规定、架构师语录等），请务必在回答中明确体现出来！\n"
    "如果你不知道答案，请直接说不知道，绝不能编造。\n"
    "上下文: {context}"
)
prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}"),
])

# 3. 格式化检索到的文档
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

# 包装成 Agent 能用的工具 (LCEL 架构 + 动态加载)
def query_vector_db(query: str) -> str:
    try:
        # 每次用的时候都重新连一下硬盘数据库，避免内存问题
        dynamic_vectorstore = Chroma(persist_directory=CHROMA_PERSIST_DIR, embedding_function=embeddings)
        retriever = dynamic_vectorstore.as_retriever(search_kwargs={"k": 5})
        
        # 核心改动：用 LCEL 管道流，解决 Python 3.14 的报错
        rag_chain = (
            {"context": retriever | format_docs, "input": RunnablePassthrough()}
            | prompt
            | llm
            | StrOutputParser()
        )
        
        # 执行管道流
        return rag_chain.invoke(query)
    except Exception as e:
        return f"文档检索失败: {e}"

ocean_vector_tool = Tool(
    name="Ocean_Document_Retrieval",
    func=query_vector_db,
    description="当你需要查询具体的【自救措施、室内外避险步骤、长篇应急预案】或者最新的防灾规定时，必须调用此文档检索工具。"
)