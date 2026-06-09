from neo4j import GraphDatabase
from pyvis.network import Network
import os
from dotenv import load_dotenv

def generate_graph_html(query_text=""):
    load_dotenv()
    # 连接本地的图数据库
    driver = GraphDatabase.driver("neo4j://localhost:7687", auth=("neo4j", os.getenv("NEO4J_PASSWORD")))
    
    # 改进了关键词提取，只取前两个字 (比如“海啸属于”就只取“海啸”)
    keyword = query_text[:2] if query_text else ""
    
    if keyword:
        # 使用 CONTAINS 进行模糊匹配
        cypher = """
        MATCH (n)-[r]->(m) 
        WHERE any(k in keys(n) WHERE toString(n[k]) CONTAINS $keyword) 
           OR any(k in keys(m) WHERE toString(m[k]) CONTAINS $keyword)
        RETURN n, r, m LIMIT 30
        """
        params = {"keyword": keyword}
    else:
        cypher = "MATCH (n)-[r]->(m) RETURN n, r, m LIMIT 40"
        params = {}

    net = Network(height="400px", width="100%", bgcolor="#0e1117", font_color="white")
    net.repulsion(node_distance=150, spring_length=200) 

    with driver.session() as session:
        result = session.run(cypher, params)
        records = list(result)
        
        # 降级策略
        if not records:
            records = list(session.run("MATCH (n)-[r]->(m) RETURN n, r, m LIMIT 40"))

        for record in records:
            n = record["n"]
            m = record["m"]
            r = record["r"]
            
            n_id = getattr(n, 'element_id', getattr(n, 'id', hash(str(n))))
            m_id = getattr(m, 'element_id', getattr(m, 'id', hash(str(m))))
            
            # 智能标签提取算法
            def get_label(node):
                # 优先找名字里带 'name' 或 '名称' 的字段
                for key, val in node.items():
                    if 'name' in key.lower() or '名称' in key:
                        return str(val)
                # 如果没找到 name，找第一个不是纯数字的值
                for key, val in node.items():
                    if not str(val).isdigit():
                        return str(val)
                return "未知节点"

            # 取出真正的中文名字
            n_name = get_label(n)
            m_name = get_label(m)
            
            net.add_node(n_id, label=n_name, color="#ff4b4b")
            net.add_node(m_id, label=m_name, color="#0068c9")
            # 把关系上的下划线去掉，显示更美观
            net.add_edge(n_id, m_id, title=str(r.type).replace('_', ' '), color="#555555")

    html_path = "knowledge_graph.html"
    net.write_html(html_path)
    driver.close()
    return html_path