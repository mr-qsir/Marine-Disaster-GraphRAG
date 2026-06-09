import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.tools import render_text_description
from langchain_core.messages import HumanMessage, AIMessage
# 导入之前搞好的工具们
from GraphTool import ocean_graph_tool
from VectorTool import ocean_vector_tool
from HybridTool import ocean_hybrid_tool
import json

load_dotenv()

# 1. 初始化 DeepSeek 大脑
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

llm = ChatOpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com", 
    model="deepseek-chat",
    temperature=0.1
)

# 把所有工具放一起
tools = [ocean_graph_tool, ocean_vector_tool, ocean_hybrid_tool] 
tool_dict = {tool.name: tool for tool in tools}

# 写给 AI 的总指令 (System Prompt)，这很重要
system_prompt = """你是一名顶级的海洋综合防灾减灾专家。 
你拥有以下工具来辅助你回答用户： 
{tools_description} 

工具使用规范： 
1. 每次只调用一个工具。 
2. 必须以 JSON 格式输出你的决策，格式如下： 
   {{"action": "工具名称", "action_input": "查询参数"}} 

你的核心任务是利用 these 工具，严谨、无幻觉地回答用户。 
- Ocean_Knowledge_Graph：仅用于查询单一的精确图谱事实（如：警报有几级？成因是什么？）。 
- Ocean_Document_Retrieval：仅用于查询单一的长篇避险指南（如：在室内怎么躲避？）。 
- Ocean_Comprehensive_Hybrid_Search：【极其重要】当用户的提问是复合型的（例如：“台风是什么引起的？遇到台风该怎么避险？”），你必须调用此综合工具，它会一次性为你取回两边的数据！ 

📝 决策流：分析用户意图 -> 选择最匹配的单一或混合工具 -> 基于返回的事实进行流式回答。严禁脱离工具结果编造数据！"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{input}"),
])

# 自己写 Agent 的逻辑 (能边生成边输出那种) 
def run_expert_system(user_input, chat_history): 
    tools_desc = render_text_description(tools) 
    current_prompt = prompt.format ( 
        tools_description=tools_desc, 
        chat_history=chat_history, 
        input =user_input 
    ) 
    
    # 第一步：AI 自己想想用哪个工具 (用户看不到这步) 
    response = llm.invoke(current_prompt) 
    content = response.content.strip() 
    
    if "{" in content and "}" in  content: 
        try : 
            json_str = content[content.find("{"):content.rfind("}")+1 ] 
            action_data = json.loads(json_str) 
            tool_name = action_data.get("action" ) 
            tool_input = action_data.get("action_input" ) 
            
            if tool_name in  tool_dict: 
                observation = tool_dict[tool_name].invoke(tool_input) 
                
                # 第二步：拿到工具结果后，AI 再组织语言 
                final_prompt = f"{current_prompt}\n\n刚才调用了工具 [{tool_name}]，它查到的客观事实如下：\n{observation}\n\n请严格根据以上事实，直接用自然语言回答用户的最初问题，不要再输出 JSON。" 
                
                # 重点：用 llm.stream 逐字生成，然后传给前端 
                for chunk in  llm.stream(final_prompt): 
                    yield  chunk.content 
                return # 结束生成 
                
        except Exception as  e: 
            yield f"⚠️ 架构师拦截：工具 [{tool_name}] 运行或解析时发生异常。\n错误详情: {e}\n" 
            return 
            
    # 如果没找到工具调用，说明 AI 觉得直接回复就行 
    yield  content 
 
 # 给外面用的接口函数 (会返回一个生成器) 
def ask_expert(query: str, chat_history=None): 
    if chat_history is None : 
        chat_history = [] 
        
    formatted_history = [] 
    for msg in  chat_history: 
        if isinstance(msg, dict ): 
            if msg.get("role") == "user" : 
                formatted_history.append(HumanMessage(content=msg.get("content", "" ))) 
            elif msg.get("role") == "assistant" : 
                formatted_history.append(AIMessage(content=msg.get("content", "" ))) 
                
    try : 
        # 直接返回生成器给前端 
        return  run_expert_system(query, formatted_history) 
    except Exception as  e: 
        # 如果出错了，就返回一个报错信息的生成器 
        def error_gen(): 
            yield f"系统运行出现异常: {e}" 
        return  error_gen() 

# 命令行里测一下多轮对话
if __name__ == "__main__":
    print("海洋防灾系统启动啦！")
    print("输入 'exit' 或 'quit' 退出系统。")
    print("-" * 60)
    
    history = []
    while True:
        user_input = input("\n👤 用户提问: ")
        if user_input.strip().lower() in ['exit', 'quit']:
            print("系统已安全关闭，再见！")
            break
            
        if not user_input.strip():
            continue
            
        print("\nAI 专家在想怎么回答...")
        try:
            answer = run_expert_system(user_input, history)
            print(f"\nAI 专家的回答:\n{answer}")
            history.append(HumanMessage(content=user_input))
            history.append(AIMessage(content=answer))
        except Exception as e:
            print(f"\n❌ 系统发生异常: {e}")
        print("-" * 60)
