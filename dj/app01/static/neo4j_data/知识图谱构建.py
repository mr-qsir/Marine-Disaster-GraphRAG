# coding:utf-8
from py2neo import Graph, Node, NodeMatcher, Relationship
from pandas import read_csv

# 连接neo4j数据库，输入地址、用户名、密码
graph = Graph('http://localhost:7474', username='neo4j', password='szhszygwt2020@')
matcher = NodeMatcher(graph)
graph.delete_all()

# 导入csv文件
filename1 = "海洋灾害-一级主题.csv"
filename2 = "海洋灾害类型-二级主题.csv"
filename3 = "常见海洋灾害-三级主题.csv"
filename4 = "灾害成因-四级主题.csv"
filename5 = "一二级主题关系表.csv"
filename6 = "二三级主题关系表.csv"
filename7 = "三四级主题关系表.csv"
filename8 = "多发季节-五级主题.csv"
filename9 = "多发地-六级主题.csv"
filename10 = "危害-七级主题.csv"
filename11 = "三五级主题关系表.csv"
filename12 = "三六级主题关系表.csv"
filename13 = "三七级主题关系表.csv"
filename14 = "发生-八级主题.csv"
filename15 = "避灾措施-九级主题.csv"
filename16 = "警报等级-十级主题.csv"
filename17 = "红一警报-十一级主题.csv"
filename18 = "橙二警报-十一级主题.csv"
filename19 = "黄三警报-十一级主题.csv"
filename20 = "蓝四警报-十一级主题.csv"
filename21 = "一十级主题关系表.csv"
filename22 = "三十一级主题关系表Ⅰ.csv"
filename23 = "三十一级主题关系表Ⅱ.csv"
filename24 = "三十一级主题关系表Ⅲ.csv"
filename25 = "三十一级主题关系表Ⅳ.csv"
filename26 = "十十一级主题关系表Ⅰ.csv"
filename27 = "十十一级主题关系表Ⅱ.csv"
filename28 = "十十一级主题关系表Ⅲ.csv"
filename29 = "十十一级主题关系表Ⅳ.csv"
filename30 = "三八级主题关系表.csv"
filename31 = "三九级主题关系表.csv"

data1 = read_csv(filename1)
data2 = read_csv(filename2)
data3 = read_csv(filename3)
data4 = read_csv(filename4)
data5 = read_csv(filename5)
data6 = read_csv(filename6)
data7 = read_csv(filename7)
data8 = read_csv(filename8)
data9 = read_csv(filename9)
data10 = read_csv(filename10)
data11 = read_csv(filename11)
data12 = read_csv(filename12)
data13 = read_csv(filename13)
data14 = read_csv(filename14)
data15 = read_csv(filename15)
data16 = read_csv(filename16)
data17 = read_csv(filename17)
data18 = read_csv(filename18)
data19 = read_csv(filename19)
data20 = read_csv(filename20)
data21 = read_csv(filename21)
data22 = read_csv(filename22)
data23 = read_csv(filename23)
data24 = read_csv(filename24)
data25 = read_csv(filename25)
data26 = read_csv(filename26)
data27 = read_csv(filename27)
data28 = read_csv(filename28)
data29 = read_csv(filename29)
data30 = read_csv(filename30)
data31 = read_csv(filename31)

print(data1)
print(data2)
print(data3)
print(data4)
print(data5)
print(data6)
print(data7)
print(data8)
print(data9)
print(data10)
print(data11)
print(data12)
print(data13)
print(data14)
print(data15)
print(data16)
print(data17)
print(data18)
print(data19)
print(data20)
print(data21)
print(data22)
print(data23)
print(data24)
print(data25)
print(data26)
print(data27)
print(data28)
print(data29)
print(data30)
print(data31)

# 创建结点
for i  in  range(0,data1.shape[0]):# data.shape[0]求行数，data.shape[1]求列数\
    node = Node('海洋灾害-一级主题',hyzh_id=str(data1.iat[i,0]),hyzh_name = str(data1.iat[i,1]))
    graph.create(node)
    print(node)
for i  in  range(0,data2.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node = Node('海洋灾害类型-二级主题',zhmc_id=str(data2.iat[i,0]),zhmc_name = str(data2.iat[i,1]))
    graph.create(node)
    print(node)
for i  in  range(0,data3.shape[0]):# data.shape[0]求行数，data.shape[1]求列数\
    node = Node('常见海洋灾害-三级主题',cjzh_id=str(data3.iat[i,0]),cjzh_name = str(data3.iat[i,1]))
    graph.create(node)
    print(node)
for i  in  range(0,data4.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node = Node('灾害成因-四级主题',zhcy_id=str(data4.iat[i,0]),zhcy_name = str(data4.iat[i,1]))
    graph.create(node)
    print(node)
for i  in  range(0,data8.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node = Node('多发季节-四级主题',dfjj_id=str(data8.iat[i,0]),dfjj_name = str(data8.iat[i,1]))
    graph.create(node)
    print(node)
for i  in  range(0,data9.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node = Node('多发地-四级主题',dfd_id=str(data9.iat[i,0]),dfd_name = str(data9.iat[i,1]))
    graph.create(node)
    print(node)
for i  in  range(0,data10.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node = Node('危害-四级主题',wh_id=str(data10.iat[i,0]),wh_name = str(data10.iat[i,1]))
    graph.create(node)
    print(node)
for i  in  range(0,data14.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node = Node('发生-四级主题',fs_id=str(data14.iat[i,0]),fs_name = str(data14.iat[i,1]))
    graph.create(node)
    print(node)
for i  in  range(0,data15.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node = Node('避灾措施-四级主题',bzcs_id=str(data15.iat[i,0]),bzcs_name = str(data15.iat[i,1]))
    graph.create(node)
    print(node)
# for i  in  range(0,data16.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
#     node = Node('警报等级-二级主题',jbdj_id=str(data16.iat[i,0]),jbdj_name = str(data16.iat[i,1]))
#     graph.create(node)
#     print(node)
for i  in  range(0,data17.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node = Node('红一警报-三级主题',Red1_id=str(data17.iat[i,0]),Red1_name = str(data17.iat[i,1]))
    graph.create(node)
    print(node)
for i  in  range(0,data18.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node = Node('橙二警报-三级主题',Orange2_id=str(data18.iat[i,0]),Orange2_name = str(data18.iat[i,1]))
    graph.create(node)
    print(node)
for i  in  range(0,data19.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node = Node('黄三警报-三级主题',Yellow3_id=str(data19.iat[i,0]),Yellow3_name = str(data19.iat[i,1]))
    graph.create(node)
    print(node)
for i  in  range(0,data20.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node = Node('蓝四警报-三级主题',Blue4_id=str(data20.iat[i,0]),Blue4_name = str(data20.iat[i,1]))
    graph.create(node)
    print(node)

# 创建关系
for i  in  range(0,data5.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node1 = matcher.match("海洋灾害类型-二级主题").where("_.zhmc_id="+"'"+str(data5.iat[i,0])+"'").first()
    node2 = matcher.match("海洋灾害-一级主题").where("_.hyzh_id="+"'"+str(data5.iat[i,1])+"'").first()
    node1_belong_node2 = Relationship(node2, str(data5.iat[i,2]), node1)
    graph.create(node1_belong_node2)
    print(node1_belong_node2)
for i  in  range(0,data6.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node1 = matcher.match("常见海洋灾害-三级主题").where("_.cjzh_id="+"'"+str(data6.iat[i,0])+"'").first()
    node2 = matcher.match("海洋灾害类型-二级主题").where("_.zhmc_id="+"'"+str(data6.iat[i,1])+"'").first()
    node1_belong_node2 = Relationship(node2, str(data6.iat[i,2]), node1)
    graph.create(node1_belong_node2)
    print(node1_belong_node2)
for i  in  range(0,data7.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node1 = matcher.match("常见海洋灾害-三级主题").where("_.cjzh_id="+"'"+str(data7.iat[i,0])+"'").first()
    node2 = matcher.match("灾害成因-四级主题").where("_.zhcy_id="+"'"+str(data7.iat[i,1])+"'").first()
    node1_belong_node2 = Relationship(node1, str(data7.iat[i,2]), node2)
    graph.create(node1_belong_node2)
    print(node1_belong_node2)
for i  in  range(0,data11.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node1 = matcher.match("常见海洋灾害-三级主题").where("_.cjzh_id="+"'"+str(data11.iat[i,0])+"'").first()
    node2 = matcher.match("多发季节-四级主题").where("_.dfjj_id="+"'"+str(data11.iat[i,1])+"'").first()
    node1_belong_node2 = Relationship(node1, str(data11.iat[i,2]), node2)
    graph.create(node1_belong_node2)
    print(node1_belong_node2)
for i  in  range(0,data12.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node1 = matcher.match("常见海洋灾害-三级主题").where("_.cjzh_id="+"'"+str(data12.iat[i,0])+"'").first()
    node2 = matcher.match("多发地-四级主题").where("_.dfd_id="+"'"+str(data12.iat[i,1])+"'").first()
    node1_belong_node2 = Relationship(node1, str(data12.iat[i,2]), node2)
    graph.create(node1_belong_node2)
    print(node1_belong_node2)
for i  in  range(0,data13.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node1 = matcher.match("常见海洋灾害-三级主题").where("_.cjzh_id="+"'"+str(data13.iat[i,0])+"'").first()
    node2 = matcher.match("危害-四级主题").where("_.wh_id="+"'"+str(data13.iat[i,1])+"'").first()
    node1_belong_node2 = Relationship(node1, str(data13.iat[i,2]), node2)
    graph.create(node1_belong_node2)
    print(node1_belong_node2)
for i  in  range(0,data30.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node1 = matcher.match("常见海洋灾害-三级主题").where("_.cjzh_id="+"'"+str(data30.iat[i,0])+"'").first()
    node2 = matcher.match("发生-四级主题").where("_.fs_id="+"'"+str(data30.iat[i,1])+"'").first()
    node1_belong_node2 = Relationship(node1, str(data30.iat[i,2]), node2)
    graph.create(node1_belong_node2)
    print(node1_belong_node2)
for i  in  range(0,data31.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node1 = matcher.match("常见海洋灾害-三级主题").where("_.cjzh_id="+"'"+str(data31.iat[i,0])+"'").first()
    node2 = matcher.match("避灾措施-四级主题").where("_.bzcs_id="+"'"+str(data31.iat[i,1])+"'").first()
    node1_belong_node2 = Relationship(node1, str(data31.iat[i,2]), node2)
    graph.create(node1_belong_node2)
    print(node1_belong_node2)
# for i  in  range(0,data21.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
#     node1 = matcher.match("海洋灾害-一级主题").where("_.hyzh_id="+"'"+str(data21.iat[i,0])+"'").first()
#     node2 = matcher.match("警报等级-二级主题").where("_.jbdj_id="+"'"+str(data21.iat[i,1])+"'").first()
#     node1_belong_node2 = Relationship(node1, str(data21.iat[i,2]), node2)
#     graph.create(node1_belong_node2)
#     print(node1_belong_node2)
for i  in  range(0,data22.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node1 = matcher.match("常见海洋灾害-三级主题").where("_.cjzh_id="+"'"+str(data22.iat[i,0])+"'").first()
    node2 = matcher.match("红一警报-三级主题").where("_.Red1_id="+"'"+str(data22.iat[i,1])+"'").first()
    node1_belong_node2 = Relationship(node1, str(data22.iat[i,2]), node2)
    graph.create(node1_belong_node2)
    print(node1_belong_node2)
for i  in  range(0,data23.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node1 = matcher.match("常见海洋灾害-三级主题").where("_.cjzh_id="+"'"+str(data23.iat[i,0])+"'").first()
    node2 = matcher.match("橙二警报-三级主题").where("_.Orange2_id="+"'"+str(data23.iat[i,1])+"'").first()
    node1_belong_node2 = Relationship(node1, str(data23.iat[i,2]), node2)
    graph.create(node1_belong_node2)
    print(node1_belong_node2)
for i  in  range(0,data24.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node1 = matcher.match("常见海洋灾害-三级主题").where("_.cjzh_id="+"'"+str(data24.iat[i,0])+"'").first()
    node2 = matcher.match("黄三警报-三级主题").where("_.Yellow3_id="+"'"+str(data24.iat[i,1])+"'").first()
    node1_belong_node2 = Relationship(node1, str(data24.iat[i,2]), node2)
    graph.create(node1_belong_node2)
    print(node1_belong_node2)
for i  in  range(0,data25.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
    node1 = matcher.match("常见海洋灾害-三级主题").where("_.cjzh_id="+"'"+str(data25.iat[i,0])+"'").first()
    node2 = matcher.match("蓝四警报-三级主题").where("_.Blue4_id="+"'"+str(data25.iat[i,1])+"'").first()
    node1_belong_node2 = Relationship(node1, str(data25.iat[i,2]), node2)
    graph.create(node1_belong_node2)
    print(node1_belong_node2)
# for i  in  range(0,data26.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
#     node1 = matcher.match("警报等级-二级主题").where("_.jbdj_id="+"'"+str(data26.iat[i,0])+"'").first()
#     node2 = matcher.match("红一警报-三级主题").where("_.Red1_id="+"'"+str(data26.iat[i,1])+"'").first()
#     node1_belong_node2 = Relationship(node1, str(data26.iat[i,2]), node2)
#     graph.create(node1_belong_node2)
#     print(node1_belong_node2)
# for i  in  range(0,data27.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
#     node1 = matcher.match("警报等级-二级主题").where("_.jbdj_id="+"'"+str(data27.iat[i,0])+"'").first()
#     node2 = matcher.match("橙二警报-三级主题").where("_.Orange2_id="+"'"+str(data27.iat[i,1])+"'").first()
#     node1_belong_node2 = Relationship(node1, str(data27.iat[i,2]), node2)
#     graph.create(node1_belong_node2)
#     print(node1_belong_node2)
# for i  in  range(0,data28.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
#     node1 = matcher.match("警报等级-二级主题").where("_.jbdj_id="+"'"+str(data28.iat[i,0])+"'").first()
#     node2 = matcher.match("黄三警报-三级主题").where("_.Yellow3_id="+"'"+str(data28.iat[i,1])+"'").first()
#     node1_belong_node2 = Relationship(node1, str(data28.iat[i,2]), node2)
#     graph.create(node1_belong_node2)
#     print(node1_belong_node2)
# for i  in  range(0,data29.shape[0]):# data.shape[0]求行数，data.shape[1]求列数
#     node1 = matcher.match("警报等级-二级主题").where("_.jbdj_id="+"'"+str(data29.iat[i,0])+"'").first()
#     node2 = matcher.match("蓝四警报-三级主题").where("_.Blue4_id="+"'"+str(data29.iat[i,1])+"'").first()
#     node1_belong_node2 = Relationship(node1, str(data29.iat[i,2]), node2)
#     graph.create(node1_belong_node2)
#     print(node1_belong_node2)