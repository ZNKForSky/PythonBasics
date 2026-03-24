# 国内外大模型 API Token 定价标准

> 价格单位：每百万 Token（国内为人民币元，国外为美元；国外按 1 USD ≈ 7.2 RMB 可换算）。  
> 价格会变动，请以各厂商**官方定价页面**为准。

---

## 一、国内厂商

### 1. DeepSeek（深度求索）

| 模型 | 输入 | 输出 | 备注 |
|------|------|------|------|
| DeepSeek-V3.2 / deepseek-chat | ¥2 | ¥3~8 | 缓存命中低至 ¥0.2 |
| DeepSeek-R1（推理） | ¥4 | ¥16 | 新用户送 500 万 token |

**官方来源**：[api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing/)

---

### 2. 阿里 通义千问（Qwen / 百炼）

| 模型 | 输入 | 输出 | 备注 |
|------|------|------|------|
| qwen-turbo | ¥0.3 | ¥0.6 | 极低价 |
| qwen-plus / qwen3.5-plus | ¥0.8~1.5 | ¥2~3.8 | ≤128K 上下文 |
| qwen-max / qwen3-max | ¥2~5 | ¥6~48 | 长上下文分档 |
| qwen-flash | 更低 | 更低 | 极速响应 |

新用户每个模型送 **100 万 token 免费**（有效期 30~90 天）。

**官方来源**：[help.aliyun.com/zh/model-studio/billing](https://help.aliyun.com/zh/model-studio/billing)

---

### 3. 字节 豆包（Doubao / 火山引擎）

| 模型 | 输入 | 输出 | 备注 |
|------|------|------|------|
| Doubao-1.5-lite-32k | ¥0.3 | ¥0.6 | 缓存命中 ¥0.06 |
| Doubao-1.5-pro-32k | ¥0.8 | ¥2 | 缓存命中 ¥0.16 |
| Seed 1.6（旗舰） | ~¥2.3 | ~¥16 | 最强能力 |

**官方来源**：[volcengine.com/docs/82379/1998171](https://www.volcengine.com/docs/82379/1998171)

---

### 4. 百度 文心一言（ERNIE / 千帆）

| 模型 | 输入 | 输出 | 备注 |
|------|------|------|------|
| ERNIE-Speed-8K | **免费** | **免费** | 永久免费，QPS 限 50 |
| ERNIE-3.5-8K | **免费** | **免费** | 永久免费，不限量 |
| ERNIE 4.5 21B / Turbo | ¥0.5~0.8 | ¥2~3.2 | 性价比高 |
| ERNIE 4.5 300B | ¥2 | ¥6.5 | 旗舰 |
| ERNIE 5.0 系列 | ¥0.6 | ¥2.4 | 32K 上下文略高 |

**官方来源**：[cloud.baidu.com/doc/qianfan/s/wmh4sv6ya](https://cloud.baidu.com/doc/qianfan/s/wmh4sv6ya)

---

### 5. 智谱（GLM）

| 模型 | 输入 | 输出 | 备注 |
|------|------|------|------|
| GLM-4-Flash | ¥0.06 | — | 极低价入门 |
| GLM-4-Air / GLM-3-Turbo | ¥0.6 | — | 通用 |
| GLM-4.5V | ¥4.3 | ¥13 | 多模态 |
| GLM-5（最新） | ¥50~60 | ¥100~120 | 旗舰，价格较高 |

**官方来源**：[open.bigmodel.cn](https://open.bigmodel.cn) / [docs.bigmodel.cn](https://docs.bigmodel.cn/)

---

### 6. MiniMax

| 模型 | 输入 | 输出 | 备注 |
|------|------|------|------|
| MiniMax M2 / M2.1（按量） | ¥2.1 | ¥8.4 | 缓存读取 ¥0.21 |
| MiniMax M2.5（OAuth / 编程套餐） | **免费** | **免费** | 通过 OAuth 或订阅套餐 |

**官方来源**：[minimaxi.com/pricing](https://www.minimaxi.com/pricing) / [platform.minimaxi.com/docs/pricing/pay-as-you-go](https://platform.minimaxi.com/docs/pricing/pay-as-you-go)

---

## 二、国外厂商

### 1. OpenAI

| 模型 | 输入（$/百万） | 输出（$/百万） | 备注 |
|------|----------------|----------------|------|
| GPT-5 Mini | $0.25 | $2.00 | 轻量 |
| GPT-5 | $1.25 | $10.00 | 主力 |
| GPT-5.4 | $2.50 | $15.00 | 最强 |
| GPT-4.1 | $3.00 | $12.00 | 上一代旗舰 |

缓存输入约 10 倍折扣；Batch API 约 50% 优惠。

**官方来源**：[platform.openai.com/docs/pricing](https://platform.openai.com/docs/pricing)

---

### 2. Anthropic（Claude）

| 模型 | 输入（$/百万） | 输出（$/百万） | 备注 |
|------|----------------|----------------|------|
| Haiku 4.5 | $1.00 | $5.00 | 轻量快速 |
| Sonnet 4.6 | $3.00 | $15.00 | 主力 |
| Opus 4.6 | $5.00 | $25.00 | 最强 |

Prompt 缓存命中约 $0.30~0.50/百万 token。

**官方来源**：[docs.anthropic.com/en/docs/about-claude/pricing](https://docs.anthropic.com/en/docs/about-claude/pricing)

---

### 3. Google（Gemini）

| 模型 | 输入（$/百万） | 输出（$/百万） | 备注 |
|------|----------------|----------------|------|
| Gemini 2.5 Flash-Lite | $0.10 | $0.40 | 极低价 |
| Gemini 2.5 Flash | $0.30 | $2.50 | 性价比高 |
| Gemini 2.5 Pro | $1.25 | $10.00 | 旗舰（≤200K 上下文） |
| Gemini 3.1 Pro Preview | $2.00 | $12.00 | 新版本 |

低量调用有免费层；Batch API 约 50% 优惠。

**官方来源**：[ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)

---

## 三、性价比参考（从便宜到贵）

| 排名 | 模型 | 输入/百万 token | 特点 |
|------|------|-----------------|------|
| 1 | 百度 ERNIE-3.5 / Speed | **¥0（免费）** | 永久免费 |
| 2 | 智谱 GLM-4-Flash | **¥0.06** | 极低价 |
| 3 | MiniMax M2.5（OAuth） | **¥0（免费）** | 编程套餐 / OAuth |
| 4 | 豆包 lite | ¥0.3 | 便宜 |
| 5 | 通义千问 qwen-turbo | ¥0.3 | 便宜 + 新用户送额度 |
| 6 | 通义千问 qwen-plus | ¥0.8 | 均衡 |
| 7 | DeepSeek V3.2 | ¥2 | 国产性价比高 |
| 8 | Gemini 2.5 Flash | $0.30 | 国外便宜主力 |
| 9 | GPT-5 | $1.25 | 贵但强 |
| 10 | Claude Sonnet 4.6 | $3 | 很贵 |

---

## 四、官方定价页面汇总

| 厂商 | 官方定价 / 计费文档 |
|------|---------------------|
| **OpenAI** | [platform.openai.com/docs/pricing](https://platform.openai.com/docs/pricing) |
| **Anthropic（Claude）** | [docs.anthropic.com/en/docs/about-claude/pricing](https://docs.anthropic.com/en/docs/about-claude/pricing) |
| **Google（Gemini）** | [ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing) |
| **阿里 通义千问（百炼）** | [help.aliyun.com/zh/model-studio/billing](https://help.aliyun.com/zh/model-studio/billing) |
| **DeepSeek** | [api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing/) |
| **百度 文心一言（千帆）** | [cloud.baidu.com/doc/qianfan/s/wmh4sv6ya](https://cloud.baidu.com/doc/qianfan/s/wmh4sv6ya) |
| **字节 豆包（火山引擎）** | [volcengine.com/docs/82379/1998171](https://www.volcengine.com/docs/82379/1998171) |
| **智谱 GLM** | [https://open.bigmodel.cn/pricing](https://open.bigmodel.cn/pricing) |
| **MiniMax** | [minimaxi.com/pricing](https://www.minimaxi.com/pricing) |

---

*文档整理自各厂商官方定价页面，价格可能随时调整，请以官网为准。*
