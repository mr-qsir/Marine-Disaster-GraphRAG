import os 
import time 
from watchdog.observers import Observer 
from watchdog.events import FileSystemEventHandler 
from langchain_community.document_loaders import TextLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter 
from langchain_huggingface import HuggingFaceEmbeddings 
from langchain_community.vectorstores import Chroma 

# 1. 初始化配置 
DOCS_DIR = "./docs" 
CHROMA_PERSIST_DIR = "./chroma_db" 

# 使用与 VectorTool 中完全一致的本地 Embedding 模型 
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2") 
vectorstore = Chroma(embedding_function=embeddings, persist_directory=CHROMA_PERSIST_DIR) 
text_splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50) 

# 2. 定义事件处理逻辑 (高鲁棒性防御版)
class DocumentSyncHandler(FileSystemEventHandler):
    def process_file(self, file_path):
        if not file_path.endswith('.txt'):
            return
            
        file_name = os.path.basename(file_path)
        
        # 过滤掉系统隐藏文件或临时文件
        if file_name.startswith('~') or file_name.startswith('.'):
            return
            
        try:
            # 【防御装甲 1】：如果是 0 字节的空文件，直接拦截，不打扰数据库
            if os.path.getsize(file_path) == 0:
                print(f"[ETL 哨兵] 💤 文件 {file_name} 为空，正在等待用户写入内容...")
                return
                
            print(f"\n[ETL 哨兵] 🚨 探测到有效文件: {file_name}")
            print(f"[ETL 哨兵] ⏳ 正在执行数据清洗与向量化注入...")
            
            loader = TextLoader(file_path, encoding="utf-8")
            docs = loader.load()
            splits = text_splitter.split_documents(docs)
            
            # 【防御装甲 2】：如果文件里只有空格回车，切片为空，直接拦截
            if not splits:
                print(f"[ETL 哨兵] ⚠️ 文件 {file_name} 未提取到有效文本，跳过入库。")
                return
                
            vectorstore.add_documents(documents=splits)
            print(f"[ETL 哨兵] ✅ 成功！{file_name} 的知识已热更新至 Agent 大脑，新增 {len(splits)} 个知识切片。")
            
        except Exception as e:
            print(f"[ETL 哨兵] ❌ 文件处理失败: {e}")

    # 监听：新建文件
    def on_created(self, event):
        if not event.is_directory:
            time.sleep(1) # 给文件系统 1 秒钟的缓冲时间释放锁
            self.process_file(event.src_path)
            
    # 监听：修改文件 (保存时触发)
    def on_modified(self, event):
        if not event.is_directory:
            time.sleep(1)
            self.process_file(event.src_path)

# 3. 启动后台监控进程 
def start_watchdog(): 
    if not os.path.exists(DOCS_DIR): 
        os.makedirs(DOCS_DIR) 
        
    event_handler = DocumentSyncHandler() 
    observer = Observer() 
    observer.schedule(event_handler, DOCS_DIR, recursive=False) 
    observer.start() 
    
    print(f"👁️‍🗨️ ETL 自动化数据管道已启动，正在实时监控 {DOCS_DIR} 目录...") 
    try: 
        while True: 
            time.sleep(1) 
    except KeyboardInterrupt: 
        observer.stop() 
        print("\n🛑 ETL 管道已安全关闭。") 
    observer.join() 

if __name__ == "__main__": 
    start_watchdog()
