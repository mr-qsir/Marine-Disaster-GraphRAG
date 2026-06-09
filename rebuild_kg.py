import os
import pandas as pd
from neo4j import GraphDatabase

class Neo4jRebuilder:
    def __init__(self, uri, user, password):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self):
        self.driver.close()

    def clear_db(self):
        with self.driver.session() as session:
            print("正在清空数据库...")
            session.run("MATCH (n) DETACH DELETE n")
            print("数据库已清空。")

    def run_query(self, query, parameters=None):
        with self.driver.session() as session:
            session.run(query, parameters)

    def import_nodes(self, file_path, label, id_col, name_col):
        if not os.path.exists(file_path):
            print(f"警告：文件 {file_path} 不存在，跳过。")
            return
        
        print(f"正在导入节点：{label} (来自 {file_path})")
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        elif file_path.endswith('.xlsx'):
            df = pd.read_excel(file_path)
        else:
            print(f"不支持的文件格式：{file_path}")
            return
            
        count = 0
        total = len(df)
        for _, row in df.iterrows():
            query = (
                f"MERGE (n:`{label}` {{{id_col}: $id}}) "
                f"SET n.{name_col} = $name"
            )
            self.run_query(query, {"id": str(row[id_col]), "name": str(row[name_col])})
            count += 1
            if count % 10 == 0 or count == total:
                print(f"进度: {count}/{total}")

    def import_relationships(self, file_path, source_label, source_id_col, target_label, target_id_col, rel_type_col=None, fixed_rel_type=None):
        if not os.path.exists(file_path):
            print(f"警告：文件 {file_path} 不存在，跳过。")
            return
        
        print(f"正在导入关系：{source_label} -> {target_label} (来自 {file_path})")
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        elif file_path.endswith('.xlsx'):
            df = pd.read_excel(file_path)
        else:
            print(f"不支持的文件格式：{file_path}")
            return

        count = 0
        total = len(df)
        for _, row in df.iterrows():
            # 使用索引以应对列名不一致的情况
            source_id = str(row.iloc[0])
            target_id = str(row.iloc[1])
            rel_type = fixed_rel_type if fixed_rel_type else str(row.iloc[2])
            
            query = (
                f"MATCH (a:`{source_label}` {{{source_id_col}: $source_id}}) "
                f"MATCH (b:`{target_label}` {{{target_id_col}: $target_id}}) "
                f"MERGE (a)-[r:`{rel_type}`]->(b)"
            )
            self.run_query(query, {
                "source_id": source_id,
                "target_id": target_id
            })
            count += 1
            if count % 10 == 0 or count == total:
                print(f"进度: {count}/{total}")

    def import_relationships_reverse(self, file_path, source_label, source_id_col, target_label, target_id_col, rel_type_col=None, fixed_rel_type=None):
        """用于那种子节点指向父节点的关系，但在图谱中我们可能想要父指向子"""
        if not os.path.exists(file_path):
            print(f"警告：文件 {file_path} 不存在，跳过。")
            return
        
        print(f"正在导入反向关系：{target_label} -> {source_label} (来自 {file_path})")
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        elif file_path.endswith('.xlsx'):
            df = pd.read_excel(file_path)
        else:
            print(f"不支持的文件格式：{file_path}")
            return

        count = 0
        total = len(df)
        for _, row in df.iterrows():
            # 使用索引以应对列名不一致的情况
            source_id = str(row.iloc[0])
            target_id = str(row.iloc[1])
            rel_type = fixed_rel_type if fixed_rel_type else str(row.iloc[2])

            query = (
                f"MATCH (a:`{source_label}` {{{source_id_col}: $source_id}}) "
                f"MATCH (b:`{target_label}` {{{target_id_col}: $target_id}}) "
                f"MERGE (b)-[r:`{rel_type}`]->(a)"
            )
            self.run_query(query, {
                "source_id": source_id,
                "target_id": target_id
            })
            count += 1
            if count % 10 == 0 or count == total:
                print(f"进度: {count}/{total}")

def main():
    # 配置信息
    URI = "neo4j://127.0.0.1:7687"
    USER = "neo4j"
    PASSWORD = "12345678"  # 用户提供的密码
    
    rebuilder = Neo4jRebuilder(URI, USER, PASSWORD)
    
    try:
        # 1. 清空数据库
        rebuilder.clear_db()

        # 2. 导入节点
        # 一级主题
        rebuilder.import_nodes("海洋灾害-一级主题.csv", "海洋灾害-一级主题", "hyzh_id", "hyzh_name")
        # 二级主题
        rebuilder.import_nodes("海洋灾害类型-二级主题.csv", "海洋灾害类型-二级主题", "zhmc_id", "zhmc_name")
        # 三级主题
        rebuilder.import_nodes("常见海洋灾害-三级主题.csv", "常见海洋灾害-三级主题", "cjzh_id", "cjzh_name")
        # 四级主题系列
        rebuilder.import_nodes("灾害成因-四级主题.csv", "灾害成因-四级主题", "zhcy_id", "zhcy_name")
        rebuilder.import_nodes("多发季节-五级主题.csv", "多发季节-四级主题", "dfjj_id", "dfjj_name")
        rebuilder.import_nodes("多发地-六级主题.csv", "多发地-四级主题", "dfd_id", "dfd_name")
        rebuilder.import_nodes("危害-七级主题.csv", "危害-四级主题", "wh_id", "wh_name")
        rebuilder.import_nodes("发生-八级主题.csv", "发生-四级主题", "fs_id", "fs_name")
        rebuilder.import_nodes("避灾措施-九级主题.csv", "避灾措施-四级主题", "bzcs_id", "bzcs_name")
        
        # 警报系列
        rebuilder.import_nodes("警报等级-十级主题.csv", "警报等级-二级主题", "jbdj_id", "jbdj_name") # 按照旧代码逻辑
        rebuilder.import_nodes("红一警报-十一级主题.csv", "红一警报-三级主题", "Red1_id", "Red1_name")
        rebuilder.import_nodes("橙二警报-十一级主题.csv", "橙二警报-三级主题", "Orange2_id", "Orange2_name")
        rebuilder.import_nodes("黄三警报-十一级主题.csv", "黄三警报-三级主题", "Yellow3_id", "Yellow3_name")
        rebuilder.import_nodes("蓝四警报-十一级主题.csv", "蓝四警报-三级主题", "Blue4_id", "Blue4_name")

        # 3. 导入关系
        # 一级 <- 二级 (导入为 一级 -> 二级)
        rebuilder.import_relationships_reverse("一二级主题关系表.csv", 
                                             "海洋灾害类型-二级主题", "zhmc_id", 
                                             "海洋灾害-一级主题", "hyzh_id", 
                                             rel_type_col="hyzh_zhmc_rel")
        
        # 二级 <- 三级 (导入为 二级 -> 三级)
        rebuilder.import_relationships_reverse("二三级主题关系表.csv", 
                                             "常见海洋灾害-三级主题", "cjzh_id", 
                                             "海洋灾害类型-二级主题", "zhmc_id", 
                                             rel_type_col="zhmc_cjzh_rel")
        
        # 三级 -> 四级系列
        rebuilder.import_relationships("三四级主题关系表.csv", "常见海洋灾害-三级主题", "cjzh_id", "灾害成因-四级主题", "zhcy_id", rel_type_col="cjzh_zhcy_rel")
        rebuilder.import_relationships("三五级主题关系表.csv", "常见海洋灾害-三级主题", "cjzh_id", "多发季节-四级主题", "dfjj_id", rel_type_col="cjzh_dfjj_rel")
        rebuilder.import_relationships("三六级主题关系表.csv", "常见海洋灾害-三级主题", "cjzh_id", "多发地-四级主题", "dfd_id", rel_type_col="cjzh_dfd_rel")
        rebuilder.import_relationships("三七级主题关系表.csv", "常见海洋灾害-三级主题", "cjzh_id", "危害-四级主题", "wh_id", rel_type_col="cjzh_wh_rel")
        rebuilder.import_relationships("三八级主题关系表.csv", "常见海洋灾害-三级主题", "cjzh_id", "发生-四级主题", "fs_id", rel_type_col="cjzh_fs_rel")
        rebuilder.import_relationships("三九级主题关系表.csv", "常见海洋灾害-三级主题", "cjzh_id", "避灾措施-四级主题", "bzcs_id", rel_type_col="cjzh_bzcs_rel")
        
        # 三级 -> 警报系列
        rebuilder.import_relationships("三十一级主题关系表Ⅰ.csv", "常见海洋灾害-三级主题", "cjzh_id", "红一警报-三级主题", "Red1_id", rel_type_col="cjzh_Red1_rel")
        rebuilder.import_relationships("三十一级主题关系表Ⅱ.csv", "常见海洋灾害-三级主题", "cjzh_id", "橙二警报-三级主题", "Orange2_id", rel_type_col="cjzh_Orange2_rel")
        rebuilder.import_relationships("三十一级主题关系表Ⅲ.csv", "常见海洋灾害-三级主题", "cjzh_id", "黄三警报-三级主题", "Yellow3_id", rel_type_col="cjzh_Yellow3_rel")
        rebuilder.import_relationships("三十一级主题关系表Ⅳ.csv", "常见海洋灾害-三级主题", "cjzh_id", "蓝四警报-三级主题", "Blue4_id", rel_type_col="cjzh_Blue4_rel")

        # 警报等级 -> 警报系列
        rebuilder.import_relationships("十十一级主题关系表Ⅰ.csv", "警报等级-二级主题", "jbdj_id", "红一警报-三级主题", "Red1_id", rel_type_col="jbdj_Red1_rel")
        rebuilder.import_relationships("十十一级主题关系表Ⅱ.csv", "警报等级-二级主题", "jbdj_id", "橙二警报-三级主题", "Orange2_id", rel_type_col="jbdj_Orange2_rel")
        rebuilder.import_relationships("十十一级主题关系表Ⅲ.csv", "警报等级-二级主题", "jbdj_id", "黄三警报-三级主题", "Yellow3_id", rel_type_col="jbdj_Yellow3_rel")
        rebuilder.import_relationships("十十一级主题关系表Ⅳ.csv", "警报等级-二级主题", "jbdj_id", "蓝四警报-三级主题", "Blue4_id", rel_type_col="jbdj_Blue4_rel")

        print("\n数据导入完成！")

    except Exception as e:
        print(f"发生错误：{e}")
    finally:
        rebuilder.close()

if __name__ == "__main__":
    main()
