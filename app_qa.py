import time

import streamlit as st

from rag import RagService

import config_data as config

# 标题
st.title("智能客服")
# 分隔符
st.divider()

if "message" not in st.session_state:
    st.session_state["message"] = [{"role": "ai", "content": "您好！有什么可以帮您？"}]

if "rag" not in st.session_state:
    st.session_state["rag"] = RagService()      # 没有则，创建一个"rag"key来调用Rag模块：历史会话记录和AI输出

for message in st.session_state["message"]:     # 一个简单for循环，把st.session_state（内置聊天历史）循环输出就可以了
    st.chat_message(message["role"]).write(message["content"])

# 在页面下方提供用户输入框
prompt = st.chat_input()

if prompt:
    # 在页面输出用户的提问
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role": "user", "content": prompt})

    ai_res_list = []
    with st.spinner("AI思考中🤔......"):
        # res = st.session_state["rag"].chain.invoke({"input": prompt}, config.session_config)
        # st.chat_message("ai").write(res)

        #流式：(a)invoke改stream即可，st.session不用for循环。。。。(b)print才用for循环
        res_stream= st.session_state["rag"].chain.stream({"input": prompt}, config.session_config)
        # stream会变成迭代器yield类型，⬇滚完一次就空了，像传送带，不会保留输出，拿就给了
        # 所以在给出迭代器前，先将它内部内容抽取一份存入列表，供给下方需要，并将迭代器原封不动返回
        def capture(generator, cache_list):     # 传入实际
            for chunk in generator:
                cache_list.append(chunk)
                yield chunk

        st.chat_message("ai").write_stream(capture(res_stream, ai_res_list))
        st.session_state["message"].append({"role": "ai", "content": "".join(ai_res_list)})    # "".join(xxx)，把xxx的字符串用""（空字符串）连接
                                                                # 例：["a", "b", "c"] -> "".join(list) -> "abc"
                                                                # 例：["a", "b", "c"] -> ",".join(list) -> "a,b,c"

