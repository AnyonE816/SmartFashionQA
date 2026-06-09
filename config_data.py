from os.path import sep

md5_path = "./md5.text"  # 修改一下，全修改

# Chroma
collection_name = 'rag'
persist_directory = "./chroma_db"

# spliter
chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ", ""]
max_split_char_number = 1000    # 文本分割的阈值

#
similarity_threshold = 1    # 检索后返回匹配的文档数量，因为向量数据库中的类型是[Document]

embedding_model = "text-embedding-v4"
chat_model = "qwen3-max"

session_config = {
    "configurable": {
        "session_id": "user_001"
    }
}