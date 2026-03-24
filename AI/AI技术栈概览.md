# AI技术栈全面概览

## 📚 目录

1. [机器学习基础](#机器学习基础)
2. [深度学习框架](#深度学习框架)
3. [大语言模型](#大语言模型)
4. [计算机视觉](#计算机视觉)
5. [自然语言处理](#自然语言处理)
6. [强化学习](#强化学习)
7. [数据处理](#数据处理)
8. [模型部署](#模型部署)
9. [AI开发工具](#ai开发工具)
10. [云平台服务](#云平台服务)

---

## 机器学习基础

### 编程语言
- **Python** - 最主流的AI开发语言
  - NumPy - 数值计算
  - Pandas - 数据处理
  - Scikit-learn - 机器学习库
- **R** - 统计分析
- **Julia** - 高性能科学计算
- **C++** - 高性能计算
- **Java/Scala** - 企业级应用

### 数学基础库
- **NumPy** - 数组和矩阵运算
- **SciPy** - 科学计算
- **SymPy** - 符号数学
- **Statsmodels** - 统计建模

### 传统机器学习
- **Scikit-learn** - 经典机器学习算法
- **XGBoost** - 梯度提升树
- **LightGBM** - 轻量级梯度提升
- **CatBoost** - 分类提升算法

---

## 深度学习框架

### 主流框架

#### PyTorch
- **特点**：动态图、研究友好、Python原生
- **生态**：TorchVision、TorchText、TorchAudio
- **应用**：学术研究、快速原型
- **优势**：灵活、调试方便

#### TensorFlow
- **特点**：静态图、生产就绪、跨平台
- **生态**：Keras、TensorFlow Lite、TensorFlow.js
- **应用**：企业级应用、移动端部署
- **优势**：成熟、工具链完整

#### JAX
- **特点**：函数式、自动微分、高性能
- **应用**：科学计算、研究
- **优势**：性能优秀、函数式编程

#### PaddlePaddle（飞桨）
- **特点**：国产框架、中文文档
- **应用**：工业应用、国产化需求
- **优势**：本土化、易用

### 高级API
- **Keras** - 高级神经网络API
- **Fast.ai** - 简化深度学习
- **PyTorch Lightning** - PyTorch高级封装

---

## 大语言模型（LLM）

### 模型架构
- **Transformer** - 基础架构
- **GPT系列** - 生成式预训练模型
- **BERT系列** - 双向编码器
- **T5** - Text-to-Text Transfer Transformer
- **LLaMA** - Meta开源大模型
- **ChatGLM** - 清华开源对话模型
- **Qwen（通义千问）** - 阿里云大模型

### 模型训练框架
- **Transformers** (Hugging Face) - 模型库和工具
- **Megatron-LM** - 大规模训练
- **DeepSpeed** - 分布式训练优化
- **FairScale** - 大规模训练工具
- **Colossal-AI** - 大规模AI训练系统

### 模型微调
- **LoRA** - 低秩适应
- **QLoRA** - 量化LoRA
- **PEFT** - 参数高效微调
- **RLHF** - 人类反馈强化学习

### 提示工程
- **LangChain** - LLM应用开发框架
- **LlamaIndex** - 数据索引和检索
- **Prompt Engineering** - 提示词工程
- **Few-shot Learning** - 少样本学习

---

## 计算机视觉

### 图像处理
- **OpenCV** - 计算机视觉库
- **PIL/Pillow** - 图像处理
- **scikit-image** - 图像处理算法

### 深度学习框架
- **TorchVision** - PyTorch视觉库
- **TensorFlow Vision** - TensorFlow视觉工具
- **MMDetection** - 目标检测框架
- **Detectron2** - Facebook目标检测

### 应用领域
- **图像分类** - ResNet、EfficientNet、Vision Transformer
- **目标检测** - YOLO、R-CNN、SSD
- **图像分割** - U-Net、DeepLab、Mask R-CNN
- **人脸识别** - FaceNet、ArcFace
- **图像生成** - GAN、Diffusion Models、Stable Diffusion

---

## 自然语言处理（NLP）

### 基础工具
- **NLTK** - 自然语言工具包
- **spaCy** - 工业级NLP库
- **jieba** - 中文分词
- **HanLP** - 中文NLP工具包

### 文本处理
- **正则表达式** - 模式匹配
- **文本预处理** - 清洗、标准化
- **词向量** - Word2Vec、GloVe、FastText
- **预训练模型** - BERT、RoBERTa、ELECTRA

### 任务框架
- **Transformers** - 预训练模型库
- **Hugging Face** - NLP模型和工具集
- **AllenNLP** - NLP研究框架

---

## 强化学习

### 框架
- **OpenAI Gym** - 强化学习环境
- **Stable-Baselines3** - 强化学习算法库
- **Ray RLlib** - 分布式强化学习
- **TensorFlow Agents** - TensorFlow强化学习

### 算法
- **DQN** - 深度Q网络
- **PPO** - 近端策略优化
- **A3C** - 异步优势行动者-评论者
- **SAC** - 软行动者-评论者

---

## 数据处理

### 数据存储
- **Pandas** - 数据分析
- **Dask** - 并行计算
- **Apache Spark** - 大数据处理
- **Polars** - 高性能数据框架

### 数据可视化
- **Matplotlib** - 基础绘图
- **Seaborn** - 统计可视化
- **Plotly** - 交互式可视化
- **Bokeh** - 交互式可视化

### 数据标注
- **Label Studio** - 数据标注平台
- **Prodigy** - 主动学习标注
- **Doccano** - 文本标注工具

---

## 模型部署

### 模型优化
- **ONNX** - 模型交换格式
- **TensorRT** - NVIDIA推理优化
- **OpenVINO** - Intel推理工具包
- **TensorFlow Lite** - 移动端部署
- **Core ML** - Apple设备部署

### 模型服务
- **TensorFlow Serving** - 模型服务框架
- **TorchServe** - PyTorch模型服务
- **Triton Inference Server** - NVIDIA推理服务器
- **FastAPI** - Python Web框架
- **Flask** - 轻量级Web框架

### 边缘计算
- **TensorFlow Lite** - 移动端
- **ONNX Runtime** - 跨平台推理
- **NCNN** - 腾讯移动端框架
- **MNN** - 阿里巴巴移动端框架

---

## AI开发工具

### 开发环境
- **Jupyter Notebook** - 交互式开发
- **JupyterLab** - 下一代Jupyter
- **VS Code** - 代码编辑器
- **PyCharm** - Python IDE

### 实验管理
- **MLflow** - 机器学习生命周期管理
- **Weights & Biases (wandb)** - 实验跟踪
- **TensorBoard** - TensorFlow可视化
- **Neptune** - 实验管理平台

### 版本控制
- **Git** - 代码版本控制
- **DVC** - 数据版本控制
- **Git LFS** - 大文件存储

### 模型管理
- **Hugging Face Hub** - 模型托管
- **Model Zoo** - 模型集合
- **MLflow Model Registry** - 模型注册表

---

## 云平台服务

### 国内云平台
- **阿里云百炼** - 大模型服务
- **腾讯云TI** - 腾讯AI服务
- **百度智能云** - 百度AI平台
- **华为云ModelArts** - 华为AI平台
- **字节跳动火山引擎** - 字节AI服务

### 国际云平台
- **AWS SageMaker** - 亚马逊机器学习
- **Google Cloud AI** - 谷歌AI服务
- **Azure ML** - 微软机器学习
- **OpenAI API** - OpenAI服务

### 模型API服务
- **OpenAI API** - GPT系列模型
- **Anthropic API** - Claude模型
- **Cohere API** - Cohere模型
- **Hugging Face Inference API** - 模型推理

---

## MCP（Model Context Protocol）工具

### 时间服务
- **Time MCP** - 实时时间获取
- 天干地支计算
- 生肖年份查询

### 地图服务
- **高德地图MCP** - 地理位置服务
- IP定位
- 地理编码/逆地理编码
- 路径规划

### 其他MCP工具
- **Jira MCP** - 项目管理
- **浏览器扩展MCP** - 网页交互
- 自定义MCP工具

---

## 数据库和存储

### 向量数据库（用于RAG）
- **Pinecone** - 向量数据库服务
- **Weaviate** - 开源向量数据库
- **Milvus** - 向量数据库
- **Chroma** - 嵌入式向量数据库
- **Qdrant** - 向量搜索引擎

### 传统数据库
- **PostgreSQL** - 关系型数据库
- **MongoDB** - NoSQL数据库
- **Redis** - 内存数据库
- **Elasticsearch** - 搜索引擎

---

## 容器化和编排

### 容器
- **Docker** - 容器化
- **Kubernetes** - 容器编排
- **Docker Compose** - 多容器应用

### 工作流
- **Apache Airflow** - 工作流管理
- **Prefect** - 现代工作流引擎
- **Kubeflow** - Kubernetes机器学习

---

## 监控和可观测性

### 模型监控
- **Evidently AI** - 模型监控
- **Arize AI** - ML可观测性
- **Fiddler AI** - 模型监控平台

### 日志和追踪
- **Prometheus** - 监控系统
- **Grafana** - 可视化平台
- **ELK Stack** - 日志分析

---

## 安全和隐私

### 隐私保护
- **Federated Learning** - 联邦学习
- **Differential Privacy** - 差分隐私
- **Homomorphic Encryption** - 同态加密

### 模型安全
- **Adversarial Robustness** - 对抗鲁棒性
- **Model Watermarking** - 模型水印
- **Explainable AI** - 可解释AI

---

## 快速参考：技术栈选择指南

### 入门学习
- Python + NumPy + Pandas + Scikit-learn
- Jupyter Notebook
- Matplotlib/Seaborn

### 深度学习研究
- PyTorch + Transformers
- Weights & Biases
- Hugging Face Hub

### 生产部署
- TensorFlow/Keras
- Docker + Kubernetes
- TensorFlow Serving / TorchServe

### 大模型应用
- LangChain + LlamaIndex
- Hugging Face Transformers
- OpenAI API / 阿里云百炼

### 移动端部署
- TensorFlow Lite
- ONNX Runtime
- Core ML (iOS)

---

## 学习路径建议

### 基础阶段
1. Python编程基础
2. 数学基础（线性代数、概率统计、微积分）
3. 机器学习基础（Scikit-learn）
4. 数据处理（Pandas、NumPy）

### 进阶阶段
1. 深度学习框架（PyTorch/TensorFlow）
2. 计算机视觉或NLP专项
3. 模型训练和调优
4. 实验管理工具

### 高级阶段
1. 大模型应用开发
2. 模型部署和优化
3. 分布式训练
4. 生产级系统设计

---

## 资源推荐

### 学习平台
- **Coursera** - 在线课程
- **edX** - 在线教育
- **Fast.ai** - 实用深度学习
- **Kaggle** - 数据科学竞赛

### 社区
- **GitHub** - 代码托管和开源
- **Stack Overflow** - 技术问答
- **Reddit r/MachineLearning** - 机器学习社区
- **Papers with Code** - 论文和代码

### 文档
- **官方文档** - 各框架官方文档
- **Hugging Face Course** - NLP课程
- **PyTorch Tutorials** - PyTorch教程

---

*最后更新：2025年1月*

