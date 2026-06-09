import os
from dotenv import load_dotenv
from neo4j import GraphDatabase
from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool
from langchain_core.prompts import PromptTemplate 

load_dotenv()

# 直接连 Neo4j，不走 langchain-neo4j 那个链了
class SimpleNeo4j:
    def __init__(self, uri, user, password):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))
    
    def query(self, query):
        with self.driver.session() as session:
            result = session.run(query)
            return [record.data() for record in result]
    
    def get_schema(self):
        # 简化版 Schema 获取
        return "节点标签: 海洋灾害-一级主题, 海洋灾害类型-二级主题, 常见海洋灾害-三级主题, 灾害成因-四级主题, 多发季节-四级主题, 多发地-四级主题, 危害-四级主题, 发生-四级主题, 避灾措施-四级主题, 警报等级-二级主题, 红一警报-三级主题, 橙二警报-三级主题, 黄三警报-三级主题, 蓝四警报-三级主题"

neo4j_db = SimpleNeo4j("bolt://localhost:7687", "neo4j", os.getenv("NEO4J_PASSWORD"))

# 2. 初始化大模型大脑
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY") 

llm = ChatOpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com",
    model="deepseek-chat",
    temperature=0 
)

# 专门搞个 Prompt，解决一些符号报错问题
CYPHER_GENERATION_TEMPLATE = """你是一个 Neo4j 专家。请根据以下图谱的 Schema，将用户的自然语言问题转化为精确的 Cypher 查询语句。
严格遵守以下规则：
1. 【横杠规则】：图谱的节点标签（如 海洋灾害-一级主题）包含横杠（-），你在编写 Cypher 时，必须给所有节点标签和关系类型加上反引号（`）包裹！！
   例如：MATCH (n:`海洋灾害-一级主题`) RETURN n
   
2. 【属性名规则】（极其重要）：
   数据库中绝对没有名为 `name` 的属性！名称字段通常带有后缀（如 hyzh_name, cjzh_name, zhmc_name 等）。
   如果你要根据名称查找某个节点（例如找“海啸”），请使用万能的 key 遍历语法进行模糊匹配，绝对不要直接写 {{name: '海啸'}}。
   正确的写法示范：
   MATCH (n:`常见海洋灾害-三级主题`) WHERE any(k in keys(n) WHERE toString(n[k]) CONTAINS '海啸')

3. 只返回生成的 Cypher 语句，不要有任何多余的解释，不要包含 Markdown 代码块标记（如 ```cypher）。

Schema:
{schema}

用户问题:
{question}"""

CYPHER_GENERATION_PROMPT = PromptTemplate(
    input_variables=["schema", "question"],
    template=CYPHER_GENERATION_TEMPLATE
)

# 自己写 Cypher 查询的逻辑
def query_graph(query: str) -> str:
    try:
        # 生成 Cypher
        cypher_prompt = CYPHER_GENERATION_PROMPT.format(schema=neo4j_db.get_schema(), question=query)
        cypher_response = llm.invoke(cypher_prompt)
        cypher_query = cypher_response.content.strip().replace("```cypher", "").replace("```", "").strip()
        
        print(f"DEBUG: 生成的 Cypher: {cypher_query}")
        
        # 执行查询
        result = neo4j_db.query(cypher_query)
        
        # 将结果转化为自然语言
        qa_template = """你是一个海洋减灾助手。请根据以下查询结果回答用户的问题。
问题: {question}
查询结果: {result}
"""
        qa_prompt = qa_template.format(question=query, result=result)
        final_answer = llm.invoke(qa_prompt)
        return final_answer.content
    except Exception as e:
        return f"图谱查询失败: {e}"

ocean_graph_tool = Tool(
    name="Ocean_Knowledge_Graph",
    func=query_graph,
    description="当用户询问海洋灾害的确定性事实时，必须优先调用此图谱工具。"
)

# 本地测试一下
if __name__ == "__main__":
    print("启动图谱工具，测一下连接...")
    test_question = "海洋灾害包含哪些一级主题？"
    print(f"测试问题: {test_question}")
    
    result = query_graph(test_question)
    print("\n" + "=" * 50)
    print(f"图谱工具给的最终答案:\n{result}")
