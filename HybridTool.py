from langchain_core.tools import Tool 
# 导入我们之前的两把单体武器 
from GraphTool import ocean_graph_tool 
from VectorTool import ocean_vector_tool 

def hybrid_search(query: str) -> str: 
    try: 
        print(f"🔄 正在并发执行混合检索，分析查询: {query}") 
        # 1. 抽取结构化图谱事实 
        graph_result = ocean_graph_tool.invoke(query) 
        
        # 2. 抽取非结构化文档指南 
        vector_result = ocean_vector_tool.invoke(query) 
        
        # 3. 数据融合成全景上下文 
        combined_context = ( 
            f"【图谱数据库返回的客观事实】:\n{graph_result}\n\n" 
            f"【文档向量库返回的防灾指南】:\n{vector_result}" 
        ) 
        return combined_context 
    except Exception as e: 
        return f"混合检索失败: {e}" 

ocean_hybrid_tool = Tool( 
    name="Ocean_Comprehensive_Hybrid_Search", 
    func=hybrid_search, 
    description="最强大的终极综合检索引擎。当你遇到复杂问题（既需要查客观事实分类，又需要查具体防灾指南）时，必须且只需调用此工具。它会同时在图谱和向量库中搜索并返回全景数据。" 
) 
