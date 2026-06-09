import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

driver = GraphDatabase.driver("bolt://127.0.0.1:7687", auth=("neo4j", os.getenv("NEO4J_PASSWORD")))
cypher = """
MATCH (n)-[r]-(m)
WHERE any(k in keys(n) WHERE toString(n[k]) CONTAINS $kw)
   OR any(k in keys(m) WHERE toString(m[k]) CONTAINS $kw)
RETURN labels(n)[0] as n_label, n, type(r) as rel, labels(m)[0] as m_label, m
LIMIT 10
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
    for kw in ["台风", "台风浪", "台风风暴", "风暴潮"]:
        print(f"\n=== {kw} ===")
        rows = list(session.run(cypher, kw=kw))
        if not rows:
            print("(无结果)")
            continue
        for rec in rows:
            n, m = dict(rec["n"]), dict(rec["m"])
            print(
                f"[{rec['n_label']}] {pick_name(n, kw)} "
                f"--({rec['rel']})--> "
                f"[{rec['m_label']}] {pick_name(m, kw)}"
            )

cypher2 = """
MATCH (d)-[r]->(h)
WHERE any(k in keys(d) WHERE toString(d[k]) CONTAINS '台风')
RETURN labels(d)[0] as d_label, d, type(r) as rel, labels(h)[0] as h_label, h
LIMIT 20
"""
print("\n=== 台风相关实体及出边 ===")
with driver.session() as session:
    for rec in session.run(cypher2):
        d, h = dict(rec["d"]), dict(rec["h"])
        print(
            f"[{rec['d_label']}] {pick_name(d, '台风')} "
            f"--({rec['rel']})--> "
            f"[{rec['h_label']}] {pick_name(h, '')}"
        )

driver.close()
