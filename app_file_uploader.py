'''
基于Streamlit完成WEB网页上传服务
Streamlit机制：WEB页面发生任何变化，都会重跑一遍程序
'''
import time

import streamlit as st
from knowledge_base import KnowledgeBaseService

# 添加网页标题
st.title("知识库更新服务")

# file_uploader
uploader_file = st.file_uploader(
    "请上传TXT文件",
    type = ['txt'],
    accept_multiple_files=False,    # 不接受多文件上传
)

# st.session_state就是一个字典：内部存储器，不会随刷新重置
if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

if uploader_file is not None:
    # 提取文件信息
    file_name = uploader_file.name
    file_type = uploader_file.type
    file_size = uploader_file.size / 1024   # B / 1024 = KB

    # 二级标题介绍文件
    st.subheader(f"文件名：{file_name}")    # 子标题
    st.write(f"文件类型：{file_type} | 文件大小：{file_size:.2f} KB")    # 跟着写

    # get_value获取文件内容 -> bytes字节数组 -> decode('utf-8')
    text = uploader_file.getvalue().decode("utf-8")

    with st.spinner("载入知识库中......"):
        time.sleep(1)
        result = st.session_state["service"].upload_by_str(text, file_type)
        st.write(result)
