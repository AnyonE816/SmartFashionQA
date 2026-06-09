'''
知识库
'''
import hashlib
import os
from datetime import datetime
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
import config_data as config
from langchain_chroma import Chroma

# 功能函数
def check_md5(md5_str:str):
    # 检查传入的md5字符串是否有重复
    if not os.path.exists(config.md5_path):    # 文件被存到哪里写在配置文件里
        # if进入表示文件不存在，不存在这个md5，没有重复，未处理过，更新向量数据库
        open(config.md5_path, 'w', encoding='utf-8').close()    # w读模式，自动打开并写入（所以本处开了就关即可）
        return False
    else:
        for line in open(config.md5_path, 'r', encoding='utf-8').readlines():
            line = line.strip()     # 处理字符串前后的空格和回车，更精确
            if line == md5_str:     # 如果内部有line等于传入md5_str（有重复）
                return True

    pass

def save_md5(md5_str:str):
    # 将传入的md5字符串保存
    with open(config.md5_path, 'a', encoding='utf-8') as f:
        f.write(md5_str + '\n')

def get_string_md5(input_str:str, encoding='utf-8'):
    # 字符串 转 md5
    # 将字符串转换为bytes字节数组
    str_bytes = input_str.encode(encoding=encoding)

    # 为什么要用md5？     因为不管文件多长多大，输出都是32位字符串来比较

    # 创建md5对象
    md5_obj = hashlib.md5()     # 得到md5对象
    md5_obj.update(str_bytes)   # 更新内容（传入即将要转换的字节）
    md5_hex = md5_obj.hexdigest()   # 得到md5的十六进制字符串

    return md5_hex

# 流程集成
class KnowledgeBaseService(object):
    def __init__(self):
        # 若文件夹不存在则创建，存在跳过
        os.makedirs(config.persist_directory, exist_ok=True)
        self.chroma = Chroma(
            collection_name=config.collection_name,     # 数据库的表名
            embedding_function=DashScopeEmbeddings(model = "text-embedding-v4"),
            persist_directory=config.persist_directory,     # 数据库内地存储路径

        )      # 向量存储的实例：Chroma向量库

        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,
            chunk_overlap=config.chunk_overlap,
            separators=config.separators,
            length_function=len,    # 用py自带len函数计算长度（是否超过chunk_size）
        )      # 文本分割器的对象

    def upload_by_str(self, data: str, filename):
        # 将传入的字符串，进行向量化，存入向量数据库中
        # 去重判断：
        # 先得到传入字符串的md5值
        md5_hex = get_string_md5(data)

        if check_md5(md5_hex):  # 检查函数
            return "[跳过]内容已存在知识库中"

        # 通过去重判断的新数据，进行文本分割，准备存入
        if len(data) > config.max_split_char_number:
            knowledge_chunks: list[str] = self.spliter.split_text(data)    # 存入数据到达一定长度再分割，不能传入"123"就分割，太短太碎片化了
        else:
            knowledge_chunks = [data]   # 保证类型统一

        metadata = {
            "source": filename,
            # 2025-01-01 10:00:00转为这个格式
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator": "小徐",
        }

        self.chroma.add_texts(  # 内容就加载到向量库中了
            # iterable -> list \ tuple 都是迭代器
            knowledge_chunks,   # 上面格式[data]格式适配
            # 原数据：字典
            metadatas=[metadata for _ in knowledge_chunks],
        )

        #
        save_md5(md5_hex)

        return "[成功]内容已经成功载入向量库"

if __name__ == '__main__':
    service = KnowledgeBaseService()
    r = service.upload_by_str("周杰伦666", "testfile")
    print(r)
