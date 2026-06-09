import os
from dotenv import load_dotenv
import json 
from langchain_openai import ChatOpenAI 
from langchain_core.messages import HumanMessage, AIMessage 
# 导入武器库 
from GraphTool import ocean_graph_tool 
from VectorTool import ocean_vector_tool 
from HybridTool import ocean_hybrid_tool 

load_dotenv()

# 1. 初始化大脑 (共享给多个 Agent 角色) 
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY") 

llm = ChatOpenAI( 
    api_key=DEEPSEEK_API_KEY, 
    base_url="https://api.deepseek.com", 
    model="deepseek-chat", 
    temperature=0.1 
) 

tool_dict = { 
    "Graph_Expert": ocean_graph_tool, 
    "Doc_Expert": ocean_vector_tool, 
    "Hybrid_Expert": ocean_hybrid_tool 
} 

# 2. 构建多智能体流水线 
def run_multi_agent_team(user_input, chat_history): 
    # Agent 1: 路由主管 (Router Agent) 
    yield "🕵️‍♂️ **[路由主管]** 正在分析您的问题意图...\n\n" 
    
    router_prompt = f"""你是一个高级路由智能体(Router Agent)。请分析用户的提问意图，决定派发给哪个具体的执行专家。 
    可选专家： 
    - Graph_Expert: 只需查询单一确定的客观事实（灾害分级、成因、多发地等）。 
    - Doc_Expert: 只需查询非结构化的长篇指南（避险步骤、急救措施等）。 
    - Hybrid_Expert: 提问是复合型的，既问事实又问指南。 
    - None: 如果只是普通的问候（如“你好”），不需要调用专家。 
    
    用户问题: {user_input} 
    历史对话: {chat_history} 
    
    请仅输出 JSON，不要有任何其他解释。格式如下： 
    {{"expert": "选择的专家名称", "query": "提炼出的搜索关键词"}}""" 
    
    try: 
        router_response = llm.invoke(router_prompt).content.strip() 
        json_str = router_response[router_response.find("{"):router_response.rfind("}")+1] 
        decision = json.loads(json_str) 
        expert_name = decision.get("expert") 
        search_query = decision.get("query") 
    except Exception as e: 
        expert_name = "None" 
        search_query = user_input 

    observation = "" 
    
    # Agent 2: 执行专员们 (Execution Agents) 
    if expert_name in tool_dict: 
        yield f"🛠️ **[执行专员]** 已接到任务，正在呼叫 `{expert_name}` 挖掘数据...\n\n" 
        try: 
            observation = tool_dict[expert_name].invoke(search_query) 
            yield f"📦 **[执行专员]** 数据挖掘完毕，已移交审核主笔。\n\n---\n\n" 
        except Exception as e: 
            yield f"❌ **[执行专员]** 挖掘数据失败: {e}\n\n" 
            return 
    else: 
        observation = "无外部工具数据，请直接与用户寒暄。" 
        yield "💬 **[路由主管]** 判定为日常对话，直接交由主笔回复。\n\n---\n\n" 

    # Agent 3: 审核主笔 (Review Agent) 
    reviewer_prompt = f"""你是一名资深的海洋防灾减灾审核主笔 (Review Agent)。 
    你的任务是拿到【执行专员】挖出的底层数据后，进行事实核验、润色总结，并以专业、温和的口吻回答用户。 
    
    【执行专员提供的数据】: 
    {observation} 
    
    【用户原始问题】: 
    {user_input} 
    
    要求： 
    1. 绝不允许编造【执行专员提供的数据】之外的任何防灾事实。 
    2. 排版清晰，直接用自然语言回答。 
    3. 如果数据提示“无外部工具数据”，请礼貌地进行日常交流。""" 

    for chunk in llm.stream(reviewer_prompt): 
        yield chunk.content 

# 3. 对接 Streamlit 的导出接口 
def ask_expert(query: str, chat_history=None): 
    if chat_history is None: 
        chat_history = [] 
        
    formatted_history = [] 
    for msg in chat_history: 
        if isinstance(msg, dict): 
            if msg.get("role") == "user": 
                formatted_history.append(HumanMessage(content=msg.get("content", ""))) 
            elif msg.get("role") == "assistant": 
                formatted_history.append(AIMessage(content=msg.get("content", ""))) 
                
    return run_multi_agent_team(query, formatted_history) 
