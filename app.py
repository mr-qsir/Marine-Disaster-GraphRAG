import streamlit as st
import streamlit.components.v1 as components
from Visualizer import generate_graph_html
import os
# 导入我们在 TeamAgent.py 中封装好的接口函数
from TeamAgent import ask_expert

# 1. 页面全局配置
st.set_page_config(
    page_title="海洋减灾智能 Agent",
    page_icon="🌊",
    layout="wide"
)

# 2. 侧边栏 UI
with st.sidebar:
    st.title("🌊 海洋灾害知识图谱与减灾系统")
    st.markdown("### 系统架构:")
    st.markdown("- **大脑**: DeepSeek-Chat")
    st.markdown("- **图谱底座**: Neo4j (GraphRAG)")
    st.markdown("- **文档底座**: Chroma (VectorRAG)")
    st.markdown("- **架构**: LangChain ReAct Agent")
    st.divider()
    if st.button("🗑️ 清空对话历史"):
        st.session_state.messages = [
            {"role": "assistant", "content": "您好！我是海洋减灾专家智能体，请问有什么我可以帮您？"}
        ]
        st.rerun()

# 3. 主界面标题
st.title("🤖 海洋综合减灾智能专家")
st.caption("我可以查询海洋灾害知识图谱（灾害分级、成因等），也可以查阅防灾应急指南。请随时向我提问。")

# 4. 初始化 Session State 存储对话历史
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "您好！我是海洋减灾专家智能体，请问有什么我可以帮您？"}
    ]

# 5. 渲染历史对话
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 6. 处理用户输入 
if prompt := st.chat_input("例如：海洋灾害包含哪些一级主题？或者：台风来了如何避险？" ): 
    # 呈现用户问题 
    st.session_state.messages.append({"role": "user", "content" : prompt}) 
    st.chat_message("user" ).write(prompt) 
    
    # 调用 Agent 思考并呈现回答 
    with st.chat_message("assistant" ): 
        # 我们现在不需要转圈圈了，因为回答会像打字机一样实时出现！ 
        try : 
            # 传入当前问题，以及去掉刚刚加进去的最后一个问题之前的历史记录 
            response_generator = ask_expert(prompt, st.session_state.messages[:-1 ]) 
            
            # ★ 核心改造点：使用 Streamlit 神器 write_stream 接收生成器 
            full_response = st.write_stream(response_generator) 
            
            # 将最终拼好的完整回答存入历史记录 
            st.session_state.messages.append({"role": "assistant", "content" : full_response}) 

            # ★ 新增视觉装甲：图谱渲染器 
            with st.expander("🕸️ 查看本次对话相关的动态知识图谱" ): 
                with st.spinner("正在绘制底层数据神经元网络..." ): 
                    html_path = generate_graph_html(prompt) 
                    if  os.path.exists(html_path): 
                        with open(html_path, 'r', encoding='utf-8') as  f: 
                            html_data = f.read() 
                        # 将 pyvis 的动态 HTML 嵌入到 Streamlit 中 
                        components.html(html_data, height=420) 
        except Exception as  e: 
            error_msg = f"抱歉，系统运行出现异常: {str(e)}" 
            st.error(error_msg) 
            st.session_state.messages.append({"role": "assistant", "content": error_msg})
