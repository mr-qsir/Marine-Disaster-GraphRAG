# -*-coding = utf-8-*-

# Topic:生成jieba分词的自定义词典
# Reference:https://blog.csdn.net/smilejiasmile/article/details/80958010

## 相关模块引入
import pandas as pd

## jiaba分词添加自定义词典，以保证灾害名称分词正确
## 自定义词典构建时，分别写入 名词 词频 词性(词性，可以省略，但建议自定义写出，方便后续使用)
# 读取原数据库
storage_df = pd.read_csv('常见海洋灾害-三级主题.csv', encoding ='utf-8')
disasterNameLst = [name for name in storage_df['cjzh_name']]
storage_df1 = pd.read_csv('海洋灾害类型-二级主题.csv', encoding ='utf-8')
disasterNameLst1 = [name for name in storage_df1['zhmc_name']]
storage_df2 = pd.read_csv('海洋灾害-一级主题.csv', encoding ='utf-8')
disasterNameLst2 = [name for name in storage_df2['hyzh_name']]
storage_df3 = pd.read_csv('警报等级-十级主题.csv', encoding ='utf-8')
disasterNameLst3 = [name for name in storage_df3['jbdj_name']]
disasterNameLst4 = ['的危害','的多发地','的成因','的I级警报','的II级警报','的III级警报','的IV级警报','多发季','的避灾措施','的曾发情况']

# 构建自定义词典
with open('selfDefiningTxt.txt', 'w', encoding ='utf-8') as f:
    for name in disasterNameLst:
        f.write(name + ' 100 nc')
        f.write('\n')
    for name in disasterNameLst1:
        f.write(name + ' 100 nb')
        f.write('\n')
    for name in disasterNameLst2:
        f.write(name + ' 100 na')
        f.write('\n')
    for name in disasterNameLst3:
        f.write(name + ' 100 nd')
        f.write('\n')

# 构建关联词典
with open('relevanceTxt.txt', 'w', encoding ='utf-8') as f:
    for name in disasterNameLst4:
        f.write(name + ' nc')
        f.write('\n')







