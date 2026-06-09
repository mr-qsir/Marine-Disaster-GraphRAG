import json

from pyecharts import options as opts
from pyecharts.charts import Graph as Graph1
from py2neo import Graph

# 初始化
size1 = 100  # 1
size2 = 70  # 2
size4 = 80  # 3
size3 = 150  # 4

size_1 = 22  # 1
size_2 = 18  # 2
size_3 = 14  # 2
size_4 = 10  # 4

size_5 = 8

cl1 = "rgba(84,112,198,0.8)"
cl2 = "rgba(145,204,117,0.8)"
cl3 = "rgba(250,200,88,0.8)"
cl4 = "rgba(238,102,102,0.8)"
cl5 = "rgba(115,192,222,0.8)"
cl6 = "rgba(59,162,114,0.8)"
cl7 = "rgba(252,132,82,0.8)"
cl8 = "rgba(154,96,180,0.8)"
cl9 = "rgba(234,124,204,0.8)"

fontFamily = '华文楷体'

flag1 = True

graph = Graph("http://localhost:7474//browser/", auth=('neo4j', 'szhszygwt2020@'))


def graphRenovate(question, species):
    nodes_data = []
    links_data = []
    categories_data = []
    # 创建中心节点
    if species == "na":
        categories_data.append(opts.GraphCategory(name="海洋灾害", symbol="circle"))
    elif species == "nb":
        categories_data.append(opts.GraphCategory(name="灾害类别", symbol="circle"))
    elif species == "nc":
        categories_data.append(opts.GraphCategory(name="灾害名称", symbol="circle"))
    nodes_data.append(opts.GraphNode(name=question, symbol_size=size1, category=0,
                                     label_opts=opts.LabelOpts(color='black', formatter="{b}", font_size=size_2,
                                                               font_family=fontFamily)))
    if species == 'na':
        # 创建下连节点
        categories_data.append(opts.GraphCategory(name="灾害类别", symbol="circle"))
        cyphere = 'match (n)-[]->(p) where n.hyzh_name ="' + str(question) + '" return n.hyzh_name,p.zhmc_name'
        data1 = graph.run(cyphere).data()
        for i in range(len(data1)):
            theseNodes = [val for key, val in data1[i].items() if val != None]
            if i <= len(data1) - 1:
                nodes_data.append(opts.GraphNode(name=theseNodes[1], symbol_size=size2, category=1,
                                                 label_opts=opts.LabelOpts(color='black', formatter="{b}",
                                                                           font_size=size_2,
                                                                           font_family=fontFamily)))
                links_data.append(opts.GraphLink(source=theseNodes[0], target=theseNodes[1], value="包括",
                                                 label_opts=opts.LabelOpts(is_show=True, position="middle",
                                                                           formatter="{c}",
                                                                           color=cl1)))
    if species == 'nb':
        # 创建上连节点
        categories_data.append(opts.GraphCategory(name="海洋灾害", symbol="circle"))
        cyphere = 'match (n)-[]->(p) where p.zhmc_name ="' + str(question) + '" return n.hyzh_name,p.zhmc_name'
        data1 = graph.run(cyphere).data()
        for i in range(len(data1)):
            theseNodes = [val for key, val in data1[i].items() if val != None]
            if i <= len(data1) - 1:
                nodes_data.append(opts.GraphNode(name=theseNodes[0], symbol_size=size3, category=1,
                                                 label_opts=opts.LabelOpts(color='black', formatter="{b}",
                                                                           font_size=size_2,
                                                                           font_family=fontFamily)))
                links_data.append(opts.GraphLink(source=theseNodes[0], target=theseNodes[1], value="包括",
                                                 label_opts=opts.LabelOpts(is_show=True, position="middle",
                                                                           formatter="{c}",
                                                                           color=cl2)))
        # 创建下连节点
        categories_data.append(opts.GraphCategory(name="同类灾害", symbol="circle"))
        cyphere = 'match (n)-[]->(p) where n.zhmc_name ="' + str(question) + '" return n.zhmc_name,p.cjzh_name'
        data1 = graph.run(cyphere).data()
        for i in range(len(data1)):
            theseNodes = [val for key, val in data1[i].items() if val != None]
            if i <= len(data1) - 1:
                nodes_data.append(opts.GraphNode(name=theseNodes[1], symbol_size=size2, category=2,
                                                 label_opts=opts.LabelOpts(color='black', formatter="{b}",
                                                                           font_size=size_2,
                                                                           font_family=fontFamily)))
                links_data.append(opts.GraphLink(source=theseNodes[0], target=theseNodes[1], value="包括",
                                                 label_opts=opts.LabelOpts(is_show=True, position="middle",
                                                                           formatter="{c}",
                                                                           color=cl1)))
    if species == 'nc':
        # 创建上连节点
        categories_data.append(opts.GraphCategory(name="灾害类别", symbol="circle"))
        cyphere = 'match (n)-[]->(p) where p.cjzh_name ="' + str(question) + '" return n.zhmc_name,p.cjzh_name'
        data1 = graph.run(cyphere).data()
        for i in range(len(data1)):
            theseNodes = [val for key, val in data1[i].items() if val != None]
            if i <= len(data1) - 1:
                print(theseNodes[0])
                nodes_data.append(opts.GraphNode(name=theseNodes[0], symbol_size=size3, category=1,
                                                 label_opts=opts.LabelOpts(color='black', formatter="{b}",
                                                                           font_size=size_2,
                                                                           font_family=fontFamily)))
                links_data.append(opts.GraphLink(source=theseNodes[0], target=theseNodes[1], value="包括",
                                                 label_opts=opts.LabelOpts(is_show=True, position="middle",
                                                                           formatter="{c}",
                                                                           color=cl2)))
        # 创建下连节点
        categories_data.append(opts.GraphCategory(name="发生情况", symbol="circle"))
        categories_data.append(opts.GraphCategory(name="常见危害", symbol="circle"))
        categories_data.append(opts.GraphCategory(name="避灾措施", symbol="circle"))
        categories_data.append(opts.GraphCategory(name="多发地带", symbol="circle"))
        categories_data.append(opts.GraphCategory(name="多发季节", symbol="circle"))
        categories_data.append(opts.GraphCategory(name="灾害成因", symbol="circle"))
        cyphere = 'match (n)-[]->(p) where n.cjzh_name ="' + str(question) + '" return n.cjzh_name,p'
        data1 = graph.run(cyphere).data()
        for i in range(len(data1)):
            theseNodes = [val for key, val in data1[i].items() if val != None]
            if i <= len(data1) - 1:
                if theseNodes[1]["fs_name"]:
                    print(theseNodes[1]["fs_name"])
                    nodes_data.append(opts.GraphNode(name=theseNodes[1]["fs_name"], symbol_size=size2, category=2,
                                                     label_opts=opts.LabelOpts(color='black',
                                                                               formatter=theseNodes[1]["fs_name"][
                                                                                         :10] + '...',
                                                                               font_size=size_2,
                                                                               font_family=fontFamily)))
                    links_data.append(
                        opts.GraphLink(source=theseNodes[0], target=theseNodes[1]["fs_name"], value="发生情况",
                                       label_opts=opts.LabelOpts(is_show=True, position="middle",
                                                                 formatter="{c}",
                                                                 color=cl3)))
                if theseNodes[1]["wh_name"]:
                    print(theseNodes[1]["wh_name"])
                    nodes_data.append(opts.GraphNode(name=theseNodes[1]["wh_name"], symbol_size=size2, category=3,
                                                     label_opts=opts.LabelOpts(color='black',
                                                                               formatter=theseNodes[1]["wh_name"][
                                                                                         :10] + '...',
                                                                               font_size=size_2,
                                                                               font_family=fontFamily)))
                    links_data.append(
                        opts.GraphLink(source=theseNodes[0], target=theseNodes[1]["wh_name"], value="常见危害",
                                       label_opts=opts.LabelOpts(is_show=True, position="middle",
                                                                 formatter="{c}",
                                                                 color=cl4)))
                if theseNodes[1]["bzcs_name"]:
                    print(theseNodes[1]["bzcs_name"])
                    nodes_data.append(opts.GraphNode(name=theseNodes[1]["bzcs_name"], symbol_size=size2, category=4,
                                                     label_opts=opts.LabelOpts(color='black',
                                                                               formatter=theseNodes[1]["bzcs_name"][
                                                                                         :10] + '...',
                                                                               font_size=size_2,
                                                                               font_family=fontFamily)))
                    links_data.append(
                        opts.GraphLink(source=theseNodes[0], target=theseNodes[1]["bzcs_name"], value="避灾措施",
                                       label_opts=opts.LabelOpts(is_show=True, position="middle",
                                                                 formatter="{c}",
                                                                 color=cl5)))
                if theseNodes[1]["dfd_name"]:
                    print(theseNodes[1]["dfd_name"])
                    nodes_data.append(opts.GraphNode(name=theseNodes[1]["dfd_name"], symbol_size=size2, category=5,
                                                     label_opts=opts.LabelOpts(color='black',
                                                                               formatter=theseNodes[1]["dfd_name"][
                                                                                         :10] + '...',
                                                                               font_size=size_2,
                                                                               font_family=fontFamily)))
                    links_data.append(
                        opts.GraphLink(source=theseNodes[0], target=theseNodes[1]["dfd_name"], value="多发地带",
                                       label_opts=opts.LabelOpts(is_show=True, position="middle",
                                                                 formatter="{c}",
                                                                 color=cl6)))
                if theseNodes[1]["dfjj_name"]:
                    print(theseNodes[1]["dfjj_name"])
                    nodes_data.append(opts.GraphNode(name=theseNodes[1]["dfjj_name"], symbol_size=size2, category=6,
                                                     label_opts=opts.LabelOpts(color='black',
                                                                               formatter=theseNodes[1]["dfjj_name"][
                                                                                         :10] + '...',
                                                                               font_size=size_2,
                                                                               font_family=fontFamily)))
                    links_data.append(
                        opts.GraphLink(source=theseNodes[0], target=theseNodes[1]["dfjj_name"], value="多发季节",
                                       label_opts=opts.LabelOpts(is_show=True, position="middle",
                                                                 formatter="{c}",
                                                                 color=cl7)))
                if theseNodes[1]["zhcy_name"]:
                    print(theseNodes[1]["zhcy_name"])
                    nodes_data.append(opts.GraphNode(name=theseNodes[1]["zhcy_name"], symbol_size=size2, category=7,
                                                     label_opts=opts.LabelOpts(color='black',
                                                                               formatter=theseNodes[1]["zhcy_name"][
                                                                                         :10] + '...',
                                                                               font_size=size_2,
                                                                               font_family=fontFamily)))
                    links_data.append(
                        opts.GraphLink(source=theseNodes[0], target=theseNodes[1]["zhcy_name"], value="灾害成因",
                                       label_opts=opts.LabelOpts(is_show=True, position="middle",
                                                                 formatter="{c}",
                                                                 color=cl8)))

    ##################################
    # 以上是准备Node和Link的信息部分
    ##################################
    demo2 = (
        Graph1(
            # 初始化配置项，参考 `global_options.InitOpts`
            init_opts=opts.InitOpts(width="100%", height="1000px")
        )
        .add(
            # 系列名称，用于 tooltip 的显示，legend 的图例筛选。
            series_name=" - -节点数据 - -",

            nodes=nodes_data,
            links=links_data,
            categories=categories_data,

            # 节点是否可拖拽，只在使用力引导布局的时候有用。
            is_draggable=True,

            # 是否在鼠标移到节点上的时候突出显示节点以及节点的边和邻接节点。
            is_focusnode=True,

            # 是否开启鼠标缩放和平移漫游。
            is_roam=True,

            # 是否旋转标签，默认不旋转。
            is_rotate_label=False,

            # 关系图节点标记的图形。
            # ECharts 提供的标记类型包括 'circle', 'rect', 'roundRect', 'triangle',
            # 'diamond', 'pin', 'arrow', 'none'
            # 可以通过 'image://url' 设置为图片，其中 URL 为图片的链接，或者 dataURI。
            symbol="circle",

            # 关系图节点标记的大小
            # 可以设置成诸如 10 这样单一的数字
            # 也可以用数组分开表示宽和高，例如 [20, 10] 表示标记宽为20，高为10。
            symbol_size=20,

            # 边的两个节点之间的距离，这个距离也会受 repulsion。
            # 支持设置成数组表达边长的范围，此时不同大小的值会线性映射到不同的长度。值越小则长度越长。
            edge_length=500,

            # 图的布局。可选：
            # 'none' 不采用任何布局，使用节点中提供的 x， y 作为节点的位置。
            # 'circular' 采用环形布局。
            # 'force' 采用力引导布局。
            layout="force",

            # 节点受到的向中心的引力因子。该值越大节点越往中心点靠拢。
            gravity=0,

            # 这个参数能减缓节点的移动速度。取值范围 0 到 1。
            friction=0.5,

            # 因为力引导布局会在多次迭代后才会稳定，这个参数决定是否显示布局的迭代动画
            # 在浏览器端节点数据较多（>100）的时候不建议关闭，布局过程会造成浏览器假死。
            is_layout_animation=True,

            # 节点之间的斥力因子。
            # 支持设置成数组表达斥力的范围，此时不同大小的值会线性映射到不同的斥力。值越大则斥力越大
            repulsion=1000,

            # 边两端的标记类型，可以是一个数组分别指定两端，也可以是单个统一指定。
            # 默认不显示标记，常见的可以设置为箭头，如下：edgeSymbol: ['circle', 'arrow']
            edge_symbol=[None, 'arrow'],

            # 边两端的标记大小，可以是一个数组分别指定两端，也可以是单个统一指定。
            edge_symbol_size=5,
            # 节点信息位置
            # label_opts=opts.LabelOpts(position="right"),
            # 连线弯曲度
            linestyle_opts=opts.LineStyleOpts(color="source", curve=0),
            # 下面是唯一一处与前面不同的地方，即标注了每一条边的含义
            # Graph 图节点边的 Label 配置（即在边上显示数据或标注的配置）
            # edge_label=opts.LabelOpts(
            #     is_show=True, position="middle", formatter="{c}" , # 已隐藏
            #     font_style='华文琥珀'
            # ),
            # 提示框设置
            tooltip_opts=opts.TooltipOpts(is_show=True, position=['78%', '5%'],
                                          extra_css_text='border: 1px solid #092147;'
                                                         'width:300px;'
                                                         'white-space: normal; word-break: break-all;',
                                          background_color="rgba(255,255,255,0.4)",
                                          textstyle_opts=opts.TextStyleOpts(font_family='华文楷体', font_size=20,
                                                                            color='rgba(0,0,0,1)'))
        )
        .set_global_opts(
            # 设置标题
            title_opts=opts.TitleOpts(title="海洋减灾知识图谱展示",
                                      title_textstyle_opts=opts.TextStyleOpts(border_width=0,
                                                                              color='rgba(238, 125, 69, 0.88)',
                                                                              font_family='华文彩云', font_size=30)),
            # 设置分类标签
            legend_opts=opts.LegendOpts(border_width=1, item_gap=45, is_show=True,
                                        textstyle_opts=opts.TextStyleOpts(border_width=0, color='black', font_size=17,
                                                                          font_family='Arial Black',
                                                                          font_weight='bold'),
                                        orient="vertical", pos_left="2%", pos_top="16%", padding=[30, 15, 30, 15],
                                        border_color='rgba(0,0,0,1)', border_radius=10)
        )
        .set_colors([
            cl1, cl2, cl3, cl4,
            cl5, cl6, cl7, cl8,
            cl9,
        ])
        # .render("E:\\djangoProject\\dj\\app01\\templates\\graph.html")
        .render("../dj/app01/templates/graph2.html")
    )
