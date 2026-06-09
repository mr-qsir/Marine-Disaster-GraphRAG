# -*-coding = utf-8-*-
'''
智能问答系统构建：
数据采集 + 问句处理 + 查询返回
'''

# 相关模块导入
import Levenshtein as Levenshtein
import jieba.posseg as pseg
import jieba
import pandas
import random
from fuzzywuzzy import fuzz
from py2neo import Graph

## 建立neo4j对象，便于后续执行cyphere语句
from pygments.lexers import python

graph = Graph("http://localhost:7474//browser/", auth=('neo4j', 'szhszygwt2020@'))

## 用户意图的判断
# 设计八类问题的匹配模板
zhmc_name = ['有什么？', '包含什么？', '主要有哪些？', '的种类有哪些？']
wh_name = ['危害', '这个灾害的主要危害是什么？', '这个灾害的主要害处是什么？', '这个灾害主要有什么害处？', '这个灾害主要有什么危害？', '这个灾害具体会造成什么危害？']
fs_name = ['曾发', '这个灾害有没有发生或出现过？', '这个灾害曾经有没有发生或出现过', '这个灾害过往发生或出现的情况是什么？']
dfd_name = ['多发地', '这个灾害主要出现的地点在哪里？', '这个灾害多发地在哪里？', '这个灾害主要发生地或所在地或波及地在哪里？']
dfjj_name = ['多发季', '这个灾害在什么季节出现？', '这个灾害的多发季节是什么时候？']
zhcy_name = ['成因', '这个灾害形成的原因是什么？', '这个灾害的成因是什么？', '这个灾害是怎么形成的？', '这个灾害发生的原因是什么？']
bzcs_name = ['避免', '预防', '这个灾害有哪些避灾措施？', '怎么预防这个灾害的发生？', '这个灾害发生后我们该怎么应对怎么处理', '这个灾害发生后我们该怎么解决怎么防备', '如何避免这个灾害的发生？']
cjzh_name = ['这类海洋灾害的具体有哪些','哪些海洋灾害属于这个类']
jbdj_name = ['警报等级', '海洋灾害的警报等级有哪些？', '海洋灾害的警报等级包含什么？']
Red1_name = ['红一级1级I级i级警报是什么','红一级1级I级i级警报关于什么','红一级1级I级i级警报有什么','什么是红一级1级I级i级警报']
Orange2_name = ['橙二级2级II级ii级警报是什么','橙二级2级II级ii级警报关于什么','橙二级2级II级ii级警报有什么','什么是橙二级2级II级ii级警报']
Yellow3_name = ['黄三级3级III级iii级警报是什么','黄三级3级III级iii级警报关于什么','黄三级3级III级iii级警报有什么','什么是黄三级3级III级iii级警报']
Blue4_name = ['蓝四级4级IV级iv级警报是什么','蓝四级4级IV级iv级警报关于什么','蓝四级4级IV级iv级警报有什么','什么是蓝四级4级IV级iv级警报']
# 设计八类问题的回答模板
zhmc_nameResponse = '{}的几大类包括：{}'
cjzh_nameResponse = '{}的分支有：{}'
wh_nameResponse = '{}的主要危害有：{}'
fs_nameResponse = '{}的曾发情况如下：{}'
dfd_nameResponse = '{}的多发地地在：{}'
dfjj_nameResponse = '{}的多发季节是：{}'
zhcy_nameResponse = '{}：{}'
bzcs_nameResponse = '应对{}的避灾措施有：{}'
Red1_nameResponse = '{}I级警报的具体情况：{}'
Orange2_nameResponse = '{}II级警报的具体情况：{}'
Yellow3_nameResponse = '{}III级警报的具体情况：{}'
Blue4_nameResponse = '{}IV级警报的具体情况：{}'
# 用户意图模板字典
stencil = {'zhcy_name': zhcy_name, 'wh_name': wh_name, 'fs_name': fs_name, 'dfd_name': dfd_name,
           'dfjj_name': dfjj_name, 'bzcs_name': bzcs_name, 'Red1_name': Red1_name,
           'Orange2_name': Orange2_name, 'Yellow3_name': Yellow3_name, 'Blue4_name': Blue4_name}
stencil1 = {'zhmc_name': zhmc_name}
stencil2 = {'cjzh_name': cjzh_name}
stencil_1 = {'`灾害成因-四级主题`': zhcy_name, '`危害-四级主题`': wh_name, '`发生-四级主题`': fs_name,
             '`多发地-四级主题`': dfd_name, '`多发季节-四级主题`': dfjj_name, '`避灾措施-四级主题`': bzcs_name,
             '`红一警报-三级主题`': Red1_name, '`橙二警报-三级主题`': Orange2_name, '`黄三警报-三级主题`': Yellow3_name,
             '`蓝四警报-三级主题`': Blue4_name}
stencil_2 = {'`海洋灾害类型-二级主题`': zhmc_name}
stencil_3 = {'`常见海洋灾害-三级主题`': cjzh_name}
# 图谱回答模板字典
responseDict = {'wh_nameResponse': wh_nameResponse, 'fs_nameResponse': fs_nameResponse,
                'dfd_nameResponse': dfd_nameResponse,
                'dfjj_nameResponse': dfjj_nameResponse, 'zhcy_nameResponse': zhcy_nameResponse,
                'bzcs_nameResponse': bzcs_nameResponse,
                'zhmc_nameResponse': zhmc_nameResponse, 'cjzh_nameResponse': cjzh_nameResponse,
                'Red1_nameResponse': Red1_nameResponse, 'Orange2_nameResponse': Orange2_nameResponse,
                'Yellow3_nameResponse': Yellow3_nameResponse, 'Blue4_nameResponse': Blue4_nameResponse}


# 由模板匹配程度猜测用户意图
## 模糊匹配参考文献：https://blog.csdn.net/Lynqwest/article/details/109806055
def AssignIntension(text):
    '''
    :param text: 用户输入的待匹配文本
    :return: dict:各种意图的匹配值
    '''
    stencilDegree = {}
    for key, value in stencil.items():
        score = 0
        for item in value:
            degree = fuzz.partial_ratio(text, item)
            score += degree
        stencilDegree[key] = score / len(value)

    return stencilDegree


def AssignIntension1(text):
    '''
    :param text: 用户输入的待匹配文本
    :return: dict:各种意图的匹配值
    '''
    stencilDegree = {}
    for key, value in stencil1.items():
        score = 0
        for item in value:
            degree = fuzz.partial_ratio(text, item)
            score += degree
        stencilDegree[key] = score / len(value)

    return stencilDegree


def AssignIntension2(text):
    '''
    :param text: 用户输入的待匹配文本
    :return: dict:各种意图的匹配值
    '''
    stencilDegree = {}
    for key, value in stencil2.items():
        score = 0
        for item in value:
            degree = fuzz.partial_ratio(text, item)
            score += degree
        stencilDegree[key] = score / len(value)

    return stencilDegree


def AssignIntension_1(text):
    '''
    :param text: 用户输入的待匹配文本
    :return: dict:各种意图的匹配值
    '''
    stencilDegree = {}
    for key, value in stencil_1.items():
        score = 0
        for item in value:
            degree = fuzz.partial_ratio(text, item)
            score += degree
        stencilDegree[key] = score / len(value)

    return stencilDegree


def AssignIntension_2(text):
    '''
    :param text: 用户输入的待匹配文本
    :return: dict:各种意图的匹配值
    '''
    stencilDegree = {}
    for key, value in stencil_2.items():
        score = 0
        for item in value:
            degree = fuzz.partial_ratio(text, item)
            score += degree
        stencilDegree[key] = score / len(value)

    return stencilDegree


def AssignIntension_3(text):
    '''
    :param text: 用户输入的待匹配文本
    :return: dict:各种意图的匹配值
    '''
    stencilDegree = {}
    for key, value in stencil_3.items():
        score = 0
        for item in value:
            degree = fuzz.partial_ratio(text, item)
            score += degree
        stencilDegree[key] = score / len(value)

    return stencilDegree


## 问句实体的提取
## 结巴分词参考文献：https://blog.csdn.net/smilejiasmile/article/details/80958010
def getDisasterName(text):

    disasterName = ''
    num = -1
    jieba.load_userdict('./selfDefiningTxt.txt')
    words = pseg.cut(text)
    for w in words:
        ## 提取对话中的灾害名称
        if w.flag == 'nc':
            disasterName = w.word
            num = 3
        elif w.flag == 'nb':
            disasterName = w.word
            num = 2
        elif w.flag == 'na':
            disasterName = w.word
            num = 1
        elif w.flag == 'nd':
            disasterName = w.word
            num = 4
    return disasterName, num

## cyphere语句生成，知识图谱查询，返回问句结果
def SearchGraph(disasterName, stencilDcit={}, stencilDcit_1={}, num={}):
    '''
    :param disasterName:待查询的灾害名称 
    :param stencilDcit: 用户意图匹配程度字典
    :return: 用户意图分类，知识图谱查询结果
    '''
    ## python中执行cyphere语句实现查询操作
    classification = [k for k, v in stencilDcit.items() if v == max(stencilDcit.values())][0]
    classification_1 = [k for k, v in stencilDcit_1.items() if v == max(stencilDcit_1.values())][0]
    if num == 3:
        print(disasterName, classification, classification_1)
        cyphere = 'match (n:`常见海洋灾害-三级主题`)-[]->(p:' + str(classification_1) + ') where n.cjzh_name = "' + str(
            disasterName) + '" return p.' + str(classification)
        thisNode = graph.run(cyphere).evaluate()
        print(thisNode)
    if num == 1:
        print(disasterName, classification, classification_1)
        cyphere = 'match (n:`海洋灾害-一级主题`)-[]->(p:' + str(classification_1) + ') where n.hyzh_name = "' + str(
            disasterName) + '" return p.' + str(classification)
        Nodedata = graph.run(cyphere).data()
        thisNode = ''
        for i in range(len(Nodedata)):
            theseNodes = [val for key, val in Nodedata[i].items() if val != None]
            if i == len(Nodedata) - 1:
                thisNode = thisNode + theseNodes[0] + '。'
            else:
                thisNode = thisNode + theseNodes[0] + '，'
    if num == 2:
        print(disasterName, classification, classification_1)
        cyphere = 'match (n:`海洋灾害类型-二级主题`)-[]->(p:' + str(classification_1) + ') where n.zhmc_name = "' + str(
            disasterName) + '" return p.' + str(classification)
        Nodedata = graph.run(cyphere).data()
        thisNode = ''
        for i in range(len(Nodedata)):
            theseNodes = [val for key, val in Nodedata[i].items() if val != None]
            if i == len(Nodedata) - 1:
                thisNode = thisNode + theseNodes[0] + '。'
            else:
                thisNode = thisNode + theseNodes[0] + '，'
    '''
    ## 若数据异常，以下代码可以检查得到的数据是否正确
    # print(disasterName+classification)
    # print(Nodedata)
    '''
    return classification, thisNode

## 根据问题模板回答问题
def respondQuery(disasterName, classification, item):
    '''
    :param disasterName: 灾害名称
    :param classification: 用户意图类别
    :param item:知识图谱查询结果 
    :return:none 
    '''
    query = classification + 'Response'
    '''
    ## 若数据异常，以下代码可以检查得到的数据是否正确
    print(query)
    '''
    response = [v for k, v in responseDict.items() if k == query][0]
    print(response.format(disasterName, item))
    print("-------------------------------------------------------------------------")

def read_tablemethod(filename):
    data = pandas.read_table(filename, header=None, delim_whitespace=True)
    return data

def perfectmatch(text, data,data1):
    num = -1
    thisNode = ''
    for i in range(len(data)):
        if text == data[0][i]:
            if data[2][i] == 'na':
                num = 1
                cyphere = 'match (n:`海洋灾害-一级主题`)-[]->(p:`海洋灾害类型-二级主题`) where n.hyzh_name = "'+str(text)+'" return p.zhmc_name'
                Nodedata = graph.run(cyphere).data()
                for j in range(len(Nodedata)):
                    theseNodes = [val for key, val in Nodedata[j].items() if val != None]
                    if j == len(Nodedata) - 1:
                        thisNode = thisNode + theseNodes[0] + '。'
                    else:
                        thisNode = thisNode + theseNodes[0] + '，'
                print("海洋灾害有" + str(len(Nodedata)) + "大类：" + thisNode)
                print("-------------------------------------------------------------------------")
            if data[2][i] == 'nb':
                num = 2
                cyphere = 'match (n:`海洋灾害类型-二级主题`)-[]->(p:`常见海洋灾害-三级主题`) where n.zhmc_name = "'+str(text)+'" return p.cjzh_name'
                Nodedata = graph.run(cyphere).data()
                for j in range(len(Nodedata)):
                    theseNodes = [val for key, val in Nodedata[j].items() if val != None]
                    if j == len(Nodedata) - 1:
                        thisNode = thisNode + theseNodes[0] + '。'
                    else:
                        thisNode = thisNode + theseNodes[0] + '，'
                print(str(text)+"海洋灾害有" + str(len(Nodedata)) + "个分支：" + thisNode)
                print("-------------------------------------------------------------------------")
            if data[2][i] == 'nc':
                num = 3
                cyphere = 'match (n:`常见海洋灾害-三级主题`)-[]->(p:`灾害成因-四级主题`) where n.cjzh_name = "'+str(text)+'" return p.zhcy_name'
                thisNode = graph.run(cyphere).evaluate()
                print(str(text)+"：" + thisNode)
                print("-------------------------------------------------------------------------")
                L1 = random.sample(range(0,len(data1)-1), 5)
                aaa = ''
                for x in range(len(L1)) :
                    aaa = aaa + text +  data1[0][L1[x]] + ' '
                print('相关搜素：'+aaa)
    return num

def main():
    data = read_tablemethod('selfDefiningTxt.txt')
    data1= read_tablemethod('relevanceTxt.txt')
    # print("字典长度" + str(len(data)))
    while (1):
        queryText = input('请输入查询信息：')
        set = perfectmatch(queryText, data,data1)
        if set == -1:
            disasterName, num = getDisasterName(queryText)
            print(num, disasterName)
            if disasterName != '':
                if num == 3:
                    dict = AssignIntension(queryText)
                    dict_1 = AssignIntension_1(queryText)
                elif num == 1:
                    dict = AssignIntension1(queryText)
                    dict_1 = AssignIntension_2(queryText)
                elif num == 2:
                    dict = AssignIntension2(queryText)
                    dict_1 = AssignIntension_3(queryText)
                classification, result = SearchGraph(disasterName, dict, dict_1, num)
                respondQuery(disasterName, classification, result)
                if num == 3:
                    L1 = random.sample(range(0, len(data1) - 1), 5)
                    aaa = ''
                    for x in range(len(L1)):
                        aaa = aaa + disasterName + data1[0][L1[x]] + ' '
                    print('相关搜素：' + aaa)
            else:
                print("未找到输入信息的相关数据！")

def main_1():
    data = read_tablemethod('selfDefiningTxt.txt')
    data1= read_tablemethod('relevanceTxt.txt')
    # print("字典长度" + str(len(data)))
    while (1):
        queryText = input('请输入查询信息：')
        set = perfectmatch(queryText, data,data1)
        if set == -1:
            disasterName, num = getDisasterName(queryText)
            print(num, disasterName)
            if disasterName != '':
                if num == 3:
                    dict = AssignIntension(queryText)
                    dict_1 = AssignIntension_1(queryText)
                elif num == 1:
                    dict = AssignIntension1(queryText)
                    dict_1 = AssignIntension_2(queryText)
                elif num == 2:
                    dict = AssignIntension2(queryText)
                    dict_1 = AssignIntension_3(queryText)
                classification, result = SearchGraph(disasterName, dict, dict_1, num)
                respondQuery(disasterName, classification, result)
                if num == 3:
                    L1 = random.sample(range(0, len(data1) - 1), 5)
                    aaa = ''
                    for x in range(len(L1)):
                        aaa = aaa + disasterName + data1[0][L1[x]] + ' '
                    print('相关搜素：' + aaa)
            else:
                print("未找到输入信息的相关数据！")

if __name__ == '__main__':
    main()
