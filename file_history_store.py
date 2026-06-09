import json
import os
from typing import Sequence
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage, message_to_dict, messages_from_dict

def get_history(session_id):
    return FileChatMessageHistory(session_id, "./chat_history")

class FileChatMessageHistory(BaseChatMessageHistory):
    # 1.初始化
    def __init__(self, session_id, store_path):
        self.session_id = session_id
        self.store_path = store_path
        # 存储文件夹 + 文件名id = 拼接成完整路径
        self.file_path = os.path.join(self.store_path, self.session_id)

        # 检查路径exist（没有则创建）
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        # 检查创建        要检查的路径名                  存在则不管它

    # 2.添加信息
    def add_messages(self, message: Sequence[BaseMessage])  ->  None:
        # Sequence序列 相当于 list、元组；所以参数message是一个信息列表，里面都是System/Human/AIMessage
        # ⚠️❗️message是历史消息记录❗️
        all_messages = list(self.messages)    # 把“历史消息记录”变成‘列表’取出
        all_messages.extend(message)        # 将新messages融入已有信息

        # 将数据同步写入到本地文件中 🌟🌟🌟
        # 类对象写入文件 -> 一堆二进制，所以加入json转格式
        # 为了方便，可将BaseMessage消息转为字典（借助json的模块以json字符串写入文件）
        # 官方message_to_dict：单个消息对象（BaseMessage类实例） ->  字典

        # new_messages = []   # 接收新信息system/human/ai
        # for message in all_messages:
        #     d = message_to_dict(message)
        #     new_messages.append(d)   # 将转化为字典的信息，存入新信息

        # ⬆️可用一行代替
        new_messages = [message_to_dict(message) for message in all_messages]
        #                                        将 all_messages里的每一个message
        #               都进行“信息转字典”这步操作，放入新信息暂存列表
        # 存入历史数据文件
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(new_messages, f)

    # 3.提取信息
    @property
    def messages(self) -> list[BaseMessage]:
        # 当前文件内： list[字典]
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                messages_data = json.load(f)    # 返回值就是：list[字典]
                return messages_from_dict(messages_data)
        except FileNotFoundError:
            return []

    # 4.清空信息记录
    def clear(self) -> None:
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump([])
