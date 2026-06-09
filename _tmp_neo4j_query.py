import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

driver = GraphDatabase.driver("bolt://localhost:7687", auth=("neo4j", os.getenv("NEO4J_PASSWORD")))
cypher = """
MATCH (n)-[r]-(m)
WHERE any(k in keys(n) WHERE toString(n[k]) CONTAINS $query)
   OR any(k in keys(m) WHERE toString(m[k]) CONTAINS $query)
RETURN labels(n)[0] as n_label, n as n_node, type(r) as rel,
       labels(m)[0] as m_label, m as m_node
LIMIT 12
"""

def pick_name(node, kw):
    for v in node.values():
        if kw in str(v):
            return str(v)
    for v in node.values():
        if v and str(v) not in ("None", ""):
            return str(v)
    return str(node)

with driver.session() as session:
    for kw in ["台风", "台风浪", "风暴潮", "次生"]:
        print(f"\n=== 关键词: {kw} ===")
        result = session.run(cypher, query=kw)
        rows = list(result)
        if not rows:
            print("(无结果)")
            continue
        for rec in rows:
            n = dict(rec["n_node"])
            m = dict(rec["m_node"])
            print(
                f"[{rec['n_label']}] {pick_name(n, kw)} "
                f"--({rec['rel']})--> "
                f"[{rec['m_label']}] {pick_name(m, kw)}"
            )

# 台风相关危害链
cypher2 = """
MATCH (d:`常见海洋灾害-三级主题`)-[r]->(h:`危害-四级主题`)
WHERE any(k in keys(d) WHERE toString(d[k]) CONTAINS '台风')
RETURN d, type(r) as rel, h
LIMIT 15
"""
print("\n=== 台风类灾害 -> 危害 ===")
with driver.session() as session:
    result = session.run(cypher2)
    for rec in result:
        d = dict(rec["d"])
        h = dict(rec["h"])
        dname = pick_name(d, "台风")
        hname = pick_name(h, "")
        print(f"{dname} --({rec['rel']})--> {hname}")

driver.close()
