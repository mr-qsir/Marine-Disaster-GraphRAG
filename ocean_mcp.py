import os
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from langchain_huggingface import HuggingFaceEmbeddings
import chromadb
from neo4j import GraphDatabase

load_dotenv()

# 1. 创建纯净的 MCP 服务端节点
mcp = FastMCP("Ocean_Disaster_MCP")

db_state = { # 全局状态字典，放数据库连接这些，initialized 标记表示有没有初始化过
    "neo4j_driver": None, 
    "chroma_collection": None, 
    "embeddings": None,
    "initialized": False
}

def init_databases():
    """ 懒加载，为了性能。不能有 print 哦！"""
    if db_state["initialized"]:
        return  
        
    # 用 127.0.0.1 而不是 localhost，密码从环境变量取
    db_state["neo4j_driver"] = GraphDatabase.driver("bolt://127.0.0.1:7687", auth=("neo4j", os.getenv("NEO4J_PASSWORD")))
    
    # 初始化其他数据库
    db_state["embeddings"] = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    current_dir = os.path.dirname(os.path.abspath(__file__))
    chroma_path = os.path.join(current_dir, "chroma_db")
    
    chroma_client = chromadb.PersistentClient(path=chroma_path)
    db_state["chroma_collection"] = chroma_client.get_or_create_collection(name="ocean_disaster_docs")
    db_state["initialized"] = True


# 暴露给其他 AI 用的工具
@mcp.tool()
async def search_marine_graph(keyword: str) -> str:
    """
    给别的 AI 用的：查海洋防灾知识图谱，找灾害实体之间的联系。
    注意：keyword 参数只能是特别简单的名词（比如："台风"、"海啸"）。
    别传一整句话！比如用户问“台风引发的次生灾害及防灾措施”，这里就只传“台风”两个字！
    """
    init_databases() 
    
    cypher_query = """
    MATCH (n)-[r]-(m)
    WHERE any(k in keys(n) WHERE toString(n[k]) CONTAINS $search_term) 
       OR any(k in keys(m) WHERE toString(m[k]) CONTAINS $search_term)
    RETURN labels(n)[0] as n_label, properties(n) as n_props, type(r) as rel, labels(m)[0] as m_label, properties(m) as m_props
    LIMIT 15
    """
    try:
        with db_state["neo4j_driver"].session() as session:
            # 把提取的极简关键词传给底层
            result = session.run(cypher_query, search_term=keyword)
            
            def extract_name(props):
                for val in props.values():
                    if isinstance(val, str) and val.strip():
                        return val
                return "未知实体"

            records = []
            for record in result:
                n_name = extract_name(record['n_props'])
                m_name = extract_name(record['m_props'])
                records.append(f"[{record['n_label']}] {n_name} --({record['rel']})--> [{record['m_label']}] {m_name}")
            
            return "\n".join(records) if records else "未查找到相关的图谱逻辑链。"
    except Exception as e:
        return f"图谱检索失败: {e}"

@mcp.tool()
async def search_marine_docs(query: str) -> str:
    """提供给外部 AI 使用：查询海洋防灾矢量知识库，获取相关的事实依据与避险指南文本。"""
    init_databases() # 每次查询前呼叫懒加载
    
    query_vector = db_state["embeddings"].embed_query(query)
    results = db_state["chroma_collection"].query(query_embeddings=[query_vector], n_results=3)
    if results['documents'] and results['documents'][0]:
        return "\n\n".join(results['documents'][0])
    return "文档库中未找到相关事实。"

# 让脚本自己能跑起来
if __name__ == "__main__":
    mcp.run()