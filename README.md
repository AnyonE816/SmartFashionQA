# SmartFashionQA：服饰领域 RAG 智能问答系统
### 📹 项目演示
<video width="800" controls>
  <source src="demo.mp4" type="video/mp4">
</video>
> 💡 若视频无法播放，可在项目根目录查看 `demo.mp4` 原文件。

## 项目介绍
SmartFashionQA 是一款基于 RAG（检索增强生成）技术的服饰垂直领域智能问答系统。基于 LangChain、Chroma 向量库与阿里通义大模型开发，支持 TXT 文档上传、MD5 文本去重、语义检索、多轮对话与会话历史本地持久化，有效解决通用大模型知识幻觉问题，可落地于服饰尺码推荐、面料洗涤养护、穿搭配色等电商咨询场景。项目采用模块化设计，代码解耦、易维护扩展。

## 核心功能
- ✅ 支持本地TXT文档上传，一键构建专属知识库
- ✅ MD5 文本去重机制，避免重复数据入库
- ✅ Chroma 向量库语义检索，精准匹配知识库内容
- ✅ 通义大模型流式输出，支持多轮上下文对话
- ✅ 对话历史本地文件持久化，会话记录不丢失
- ✅ 全参数可配置：文本分割、检索阈值、模型选择等

## 技术栈
| 模块 | 技术选型 |
|:----:|:----:|
| 交互界面 | Streamlit |
| RAG 框架 | LangChain 生态 |
| 向量数据库 | Chroma |
| 大模型&向量模型 | 阿里通义千问 DashScope |
| 数据处理 | Python 原生库 |

## 项目架构
```bash
├── data/
│   ├── 尺码推荐.txt
│   ├── 洗涤养护.txt
│   └── 颜色选择.txt
├── app_file_uploader.py
├── app_qa.py
├── config_data.py
├── file_history_store.py
├── knowledge_base.py
├── rag.py
├── vector_stores.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 目录说明
| 目录 / 文件                | 功能说明 |
|------------------------| ---- |
| data/	                 | 静态知识库目录，存放服饰尺码、洗涤、配色等业务文档 |
| app_file_uploader.py   | 知识库上传页面，负责导入 TXT 文档并入库 |
| app_qa.py              | 智能问答主页面，实现流式对话、多轮交互 |
| config_data.py         | 全局配置文件，统一管理模型、分割规则、检索参数 |
| file_history_store.py	 | 对话历史持久化模块，实现会话本地存储 | 
| knowledge_base.py      | 知识库核心：文本分割、MD5 去重、向量入库 |
| rag.py                 | RAG 主链路：检索、提示词拼接、模型调用 |
| vector_stores.py       | Chroma 向量库封装，提供检索能力 |
| requirements.txt       | 项目依赖清单，一键安装第三方库 | 

## 快速开始
### 1. 克隆项目（替换为你的GitHub真实地址）
```text
git clone https://github.com/AnyonE816/SmartFashionQA.git
cd SmartFashionQA
```

### 2. 安装项目依赖
```text
pip install -r requirements.txt
```

### 3. 启动【知识库上传页面】（新增/更新知识库）
```text
streamlit run app_file_uploader.py
```

### 4. 启动【智能问答主页面】（核心交互）
```text
streamlit run app_qa.py
```