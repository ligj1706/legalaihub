# 法律 AI Hub

[English](README.md) · **中文版** · [贡献指南](CONTRIBUTING.md)

![Updated](https://img.shields.io/badge/updated-2026--12-brightgreen)

> **一份法律 AI 开源生态的观察——都有什么、各自做什么、这个领域在往哪走。**

收录**与法律工作相关的开源项目**，从底层基础设施到面向终端用户的产品：

- **可自托管或开源的完整法律 AI 平台**：合同审查、法律研究、案件管理等一体化工作台，可整体部署。
- **法律 Agent 框架与编排**：面向法律工作的 agent 框架、多 agent 编排与 harness。
- **通用 Agent Harness（可用于法律）**：法律项目实际基于的通用 agent harness。
- **开源法律模型**：可下载运行的法律领域语言模型。
- **数据与语料（仅代码）**：提供构建法律数据集代码的仓库——法条爬虫、法院爬虫、语料构建。
- **基准与评测**：法律 AI 的评测集、基准与 rubric。
- **MCP 服务器**：把法律数据与工具暴露给任意支持 MCP 的 agent 的服务器。
- **Agent 技能与提示词包**：封装法律流程的可复用 SKILL.md / 提示词包。
- **检索与引证工具**：引证解析、核验、法律检索与 RAG 基础设施。
- **文档处理**：法律文件的 OCR、解析、脱敏、红线与版本比对。
- **其他 Awesome 列表**：其他法律开源索引——也值得看。

**怎么看：**

- 按项目**是什么**分类——服务器、技能、模型、数据、工具、评测、平台。
- 每条带状态标记和日期：🟢 12 个月内更新 · 🟡 12–24 个月 · 🔴 24 个月以上或已归档。
  日期仅供参考，用之前请自行核实项目现状。
- 少数模型条目指向 Hugging Face——模型本来就发布在那里。

**这份列表呈现的情况：** 最早那批法律领域基础模型（ChatLaw、DISC-LawLLM、lawyer-llama）
已成为安静的历史层；近期的活跃转移到 MCP 服务器、Agent 技能，以及小国团队做的开源模型上——
XLaw-JP 通过日本法考、OpenThai 能引用泰国法条、瑞士 AI Initiative 的 Apertus。
下面 63 个 MCP 服务器和 61 个技能包，是这些活动最集中的地方。

---

## 目录

- [可自托管或开源的完整法律 AI 平台](#可自托管或开源的完整法律-ai-平台)
- [法律 Agent 框架与编排](#法律-agent-框架与编排)
- [通用 Agent Harness（可用于法律）](#通用-agent-harness可用于法律)
- [开源法律模型](#开源法律模型)
- [数据与语料（仅代码）](#数据与语料仅代码)
- [基准与评测](#基准与评测)
- [MCP 服务器](#mcp-服务器)
- [Agent 技能与提示词包](#agent-技能与提示词包)
- [检索与引证工具](#检索与引证工具)
- [文档处理](#文档处理)
- [其他 Awesome 列表](#其他-awesome-列表)
---

## 可自托管或开源的完整法律 AI 平台

合同审查、法律研究、案件管理等一体化工作台，可整体部署。

- [firelex/suzielaw](https://github.com/firelex/suzielaw) — Harvey 的开源替代。法律 AI 工作台，律师可与专用助理对话、上传合同与文件 · `TS` `MIT` 🟢 2026-10-07
- [open-legal-products/mike](https://github.com/open-legal-products/mike) — 开源法律 AI 平台 · `TS` `MIT` 🟢 2026-12-09
- [FuturixAI-and-Quantum-Works/Prism-Legal-OS](https://github.com/FuturixAI-and-Quantum-Works/Prism-Legal-OS) — 用于合同分析、法律研究和诉讼的开源法律 AI · `TS` `AGPL` 🟢 2026-10-03
- [openlegaldata/oldp](https://github.com/openlegaldata/oldp) — 开放法律数据平台 · `Py` `MIT` 🟢 2026-12-04
- [discover-legal/BigLaw](https://github.com/discover-legal/BigLaw) — 面向法律工作的 AI · `Go` `Apache` 🟢 2026-12-03
- [jlawyerorg/j-lawyer-org](https://github.com/jlawyerorg/j-lawyer-org) — j-lawyer.org 核心项目与构建 · `AGPL` 🟢 2026-12-07
- [antrc2/R2AI2026-BUILD-AI-LEGAL-ASSISTANT](https://github.com/antrc2/R2AI2026-BUILD-AI-LEGAL-ASSISTANT) — 法律 RAG 聊天机器人——越南法律问答 API · `Py` 🟢 2026-07-24
- [SuffolkLITLab/docassemble-AssemblyLine](https://github.com/SuffolkLITLab/docassemble-AssemblyLine) — 从一纸法院表格，快速变成 Docassemble 驱动的分步引导式 Web 应用 · `Py` `MIT` 🟢 2026-12-08
- [leo123-tto/case-board](https://github.com/leo123-tto/case-board) — 案件看板 CaseBoard · 免费律师案件管理软件与本地优先法律 AI 办案工作台 (0.4.x 开源源码；0.5 新版免费下载见 lawtools.top) \| Local-first Legal AI W… · `Rs` 🟢 2026-12-07
- [HeShen-1/AI-Powered-LegalComplianceAssistant](https://github.com/HeShen-1/AI-Powered-LegalComplianceAssistant) — 本项目是一个集自动化审查、智能化问答、专业化报告生成于一体的 AI 法律服务平台，旨在帮助中小企业和律师事务所提高合同审查效率，降低法律风险。平台通过先进的 AI 技术，实现了对法律文本的深度理解和分析，为用户提供… · `Jv` `Apache` 🟢 2026-03-09
- [Lawyer-ray/FachuanHybridSystem](https://github.com/Lawyer-ray/FachuanHybridSystem) — 源码公开 · 私有化部署 · 数据自持 · 不是 Demo，是 7×24 跑在生产环境的那一套 · 🟢 2026-12-09
- [Samix2026/saudi-legal-ai-framework](https://github.com/Samix2026/saudi-legal-ai-framework) — 仅供初步检索——不构成法律意见 · `MIT` 🟢 2026-12-02
- [Youchu-lawhub/cn-litigation-toolkit](https://github.com/Youchu-lawhub/cn-litigation-toolkit) — cn-litigation-toolkit — 面向执业律师与公司法务的全流程诉讼工具箱 · 🟢 2026-07-11
- [lawflow-boop/LawLink](https://github.com/lawflow-boop/LawLink) — 事有经纬，案有始终。面向独立律师与小型律所的开源自部署案件管理系统：墨案工作台、管理后台、审批、法院来件、财务与归档。Open-source, self-hosted legal case management. · `TS` `MIT` 🟢 2026-11-02
- [sanketjadhav09/ClearClause-Legal-AI-Assistant](https://github.com/sanketjadhav09/ClearClause-Legal-AI-Assistant) — ClearClause —— 法律 AI 助理 · `MIT` 🟢 2026-06-06
- [varunreddy03-builds/vidhi-legal-platform](https://github.com/varunreddy03-builds/vidhi-legal-platform) — AI 辅助，资料支撑，图谱连接，逻辑验证，律师决定 · 🟢 2026-11-19
- [Vaquill-AI/google-docs-addon](https://github.com/Vaquill-AI/google-docs-addon) — 面向 Google Docs 的法律 AI 合同 Copilot。Svelte 5 + Apps Script 轻客户端，带原生修订痕迹红线 · `Sv` `Apache` 🟢 2026-09-06
- [stepuplaw/elder-fraud-toolkit](https://github.com/stepuplaw/elder-fraud-toolkit) — 面向三大征信机构的信用冻结函生成器（自助或代理/监护人路径），以及一键防欺诈 · `TS` `MIT` 🟢 2026-09-28
- [llSourcell/InstantLegalDotAI](https://github.com/llSourcell/InstantLegalDotAI) — 用 AI 生成法律文书的完整 Web 应用 · `HTML` `MIT` 🟡 2025-08-19
- [derekgan08/CaseAce-law-firm-management-system-backend](https://github.com/derekgan08/CaseAce-law-firm-management-system-backend) — Web 工程与技术课程项目：CaseAce 后端 · 🟡 2024-12-21
- [foxminchan/LawKnowledge](https://github.com/foxminchan/LawKnowledge) — 基于越南法典与法律文书数据库的法律知识检索问答应用 · `TS` `MIT` 🔴 2024-03-17
- [openlawteam/openlaw-core](https://github.com/openlawteam/openlaw-core) — OpenLaw 项目共享的 Scala 库 · `Apache` 🔴 2021-08-03
- [firica/legalai](https://github.com/firica/legalai) — 面向欧盟 AI 法规的 AI 助理 · `Py` 🔴 2024-07-07
- [judsonmitchell/ClinicCases](https://github.com/judsonmitchell/ClinicCases) — ClinicCases：专为法学院诊所设计的 Web 案件管理系统 · `HTML` 🔴 2023-09-30

## 法律 Agent 框架与编排

面向法律工作的 agent 框架、多 agent 编排与 harness。

- [AnttiHero/lavern](https://github.com/AnttiHero/lavern) — 一家 agentic 律所。67 个专家 AI agent 通过有证据支撑的辩论审阅文书，带强制人工闸门 · `TS` `Apache-2.0` 🟢 2026-09-05
- [eigenweltlabs/legalwork](https://github.com/eigenweltlabs/legalwork) — LegalWork —— Eigenwelt Labs 出品的律所本地 computer-use agent。在本机审阅、红线与起草文书 · `TS` `MIT` 🟢 2026-12-09
- [vikashjeyaraman/opencouncil-contract-inspector](https://github.com/vikashjeyaraman/opencouncil-contract-inspector) — 2026 已验证的多 agent AI 审阅系统——裁决驱动的质量控制 · 🟢 2026-12-10
- [meta-models/legal-agent-workshop](https://github.com/meta-models/legal-agent-workshop) — 使用 Muse Code 与 Muse Spark 构建 AI 法律 agent 的代码 · `Py` `MIT` 🟢 2026-11-06
- [XMUDeepLIT/LegalGraphRAG](https://github.com/XMUDeepLIT/LegalGraphRAG) — LegalGraphRAG：用于可靠法律推理的多 agent 图谱检索增强生成（ACL'26 Main）官方代码 · `Py` 🟢 2026-10-31
- [WenzhuoXu/lawgent](https://github.com/WenzhuoXu/lawgent) — Lawgent —— 开源法律 AI agent。覆盖 23 个法域的 40 个官方法律数据库，带引证核验；可跑在自己的循环里或 Claude Code 中 · `Py` `MIT` 🟢 2026-11-29

## 通用 Agent Harness（可用于法律）

法律项目实际基于的通用 agent harness。

- [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) — DeepSeek Harness：一切皆插件 · `TS` `MIT` 🟢 2026-12-05
- [anomalyco/opencode](https://github.com/anomalyco/opencode) — 终端里的开源 coding agent，Claude Code 的替代品。 · `TS` `MIT` 🟢 2026-12-10
- [earendil-works/pi](https://github.com/earendil-works/pi) — 极简可扩展的终端 coding agent harness——agent loop、TUI 与 coding CLI，Claude Code 的替代品。 · `TS` `MIT` 🟢 2026-12-10
- [HKUDS/nanobot](https://github.com/HKUDS/nanobot) — 轻量开源个人 agent · `Py` `MIT` 🟢 2026-12-10
- [codewhale-hq/Codewhale](https://github.com/codewhale-hq/Codewhale) — 开源 Rust coding agent，支持终端、Web 与桌面。任意模型、多 agent 编队、MCP 与插件、操作系统沙箱 · `Rs` `MIT` 🟢 2026-12-10
- [esengine/DeepSeek-Reasonix](https://github.com/esengine/DeepSeek-Reasonix) — 面向复杂软件工程任务的可靠 coding agent · `Go` `MIT` 🟢 2026-11-12
- [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI) — 把任意网站变成 CLI，并为 AI agent 自动化你已登录的 Chrome（Claude Code、Cursor、MCP） · `JS` `Apache-2.0` 🟢 2026-12-09
- [omnigent-ai/omnigent](https://github.com/omnigent-ai/omnigent) — Omnigent —— 开源 AI agent 框架与元 harness：可编排 Claude Code、Codex、Cursor、Pi 与自定义 agent · `Py` `Apache-2.0` 🟢 2026-12-10
- [aden-hive/hive](https://github.com/aden-hive/hive) — 面向生产级 AI 的多 agent harness · `Py` `Apache-2.0` 🟢 2026-12-10
- [iAmCorey/Wake](https://github.com/iAmCorey/Wake) — 把所有 AI agent 会话集中到一处——浏览、搜索、恢复。Rust + GPUI · `Rs` `MIT` 🟢 2026-11-25
- [agentplugins/agent-plugins-spec](https://github.com/agentplugins/agent-plugins-spec) — Agent Plugins —— 把 agent 扩展打包为可分发包的开放标准 · 🟢 2026-12-10
- [hieuphung97/dely](https://github.com/hieuphung97/dely) — 多 harness 控制协议：把请求转成经批准的设计契约，编排隔离的工人会话 · `JS` `MIT` 🟢 2026-11-20

## 开源法律模型

可下载运行的法律领域语言模型。

- [Ramseygithub/ai-legal-compliance-assistant](https://github.com/Ramseygithub/ai-legal-compliance-assistant) — AI 法律合规助理：针对酒精饮料定价法规，抽取、分析并解释纽约州法规 · `Py` 🟢 2026-02-03
- [Jeryi-Sun/LLM-and-Law](https://github.com/Jeryi-Sun/LLM-and-Law) — 本仓库专门汇总法律领域大语言模型相关论文 · 🟢 2026-12-08
- [el1ght/aulite](https://github.com/el1ght/aulite) — 面向 AI 系统的欧盟 AI 法案合规代理 · `TS` 🟢 2026-06-14
- [QiYao-Wang/AutoPatent](https://github.com/QiYao-Wang/AutoPatent) — AutoPatent 官方仓库（JCIP 2026） · `JS` 🟢 2026-01-04
- [Paparusi/legal-ai-agent](https://github.com/Paparusi/legal-ai-agent) — 越南语 \| 英语 · `Py` `MIT` 🟢 2026-03-21
- [zoharbabin/due-diligence-agents](https://github.com/zoharbabin/due-diligence-agents) — 法律标注一种风险，财务标注另一种 · `Py` `Apache` 🟢 2026-12-04
- [adityaprasad-sudo/ExploreSingapore](https://github.com/adityaprasad-sudo/ExploreSingapore) — 面向新加坡法律、政策与历史的精密 RAG 智能引擎 · `Py` `MIT` 🟢 2026-04-21
- [sure-scale/doc-haus](https://github.com/sure-scale/doc-haus) — 开源法律 AI agent。文档留在你的硬盘，红线以 Word 修订痕迹返回。OpenCode 分支 · `TS` `GPL3` 🟢 2026-11-28
- [Ranjith00005/LawLens](https://github.com/Ranjith00005/LawLens) — AI 法律研究助理，从 PDF 文档中提供法律咨询、案件结果预测与报告生成 · `Py` `MIT` 🟢 2026-09-07
- [Hazrat-Ali9/LLM-based-Bangla-Legal-Document-Understanding](https://github.com/Hazrat-Ali9/LLM-based-Bangla-Legal-Document-Understanding) — 用大语言模型理解孟加拉语法律文书 · 🟢 2026-08-15
- [CSHaitao/LegalAgentBench](https://github.com/CSHaitao/LegalAgentBench) — LegalAgentBench：法律领域 LLM agent 评测（论文官方仓库） · `Py` 🟢 2026-04-10
- [aieng-abdullah/production-rag-assistant](https://github.com/aieng-abdullah/production-rag-assistant) — 面向法律与学术文档的 RAG，带引用级核验：每个论断都引用源文本块并核对原文 · `Py` `MIT` 🟢 2026-10-24
- [janderswag/docuchat.app](https://github.com/janderswag/docuchat.app) — 面向律师的私有自托管文档问答：解析法律 PDF，用本地开源 LLM（Ollama）查询 · `Py` `MIT` 🟢 2026-07-22
- [jaablon/buried-events-parser](https://github.com/jaablon/buried-events-parser) — 在 SEC 8-K 文件中找出申报人未披露的重大事件。纯 Python 正则分类器，不用 LLM · `Py` `MIT` 🟢 2026-06-19
- [nmhieuhieuhieu/LegalChatbotVN_UETThesis](https://github.com/nmhieuhieuhieu/LegalChatbotVN_UETThesis) — 面向越南法律的 AI 法律咨询系统 · `MIT` 🟢 2026-05-14
- [iapp/openthai2.0-legal-thaillm-nemotron-3-nano-30b-a3b](https://huggingface.co/iapp/openthai2.0-legal-thaillm-nemotron-3-nano-30b-a3b) — OpenThai 2.0 Legal —— Nemotron-3 上的 30B MoE（约 3B 激活），用 NeMo 训练（CPT/SFT/GRPO）。闭卷记住泰国法条并按 JSON 引用法名与条号；民法商法召回… · `NVIDIA Open Model` 🟢 2026-07
- [ivo/sage](https://aidb.intlo.com/blog/2026-10-03-ivo-releases-ivo-sage-first-open-source-legal-ai-model-post-trained-f) — Ivo Sage —— DeepSeek V4 Flash 底座，后训练；LAB 全过率 7.2%→15.6% · `Open` 🟢 2026-10
- [litil/litil-one](https://litil.ai/litil-one) — LiTiL One —— 27B（16.5GB），基于 Qwen3.8-27B 后训练；单张工作站显卡可跑；LAB Contracts 13.3%，胜过 Kimi K3 与 Opus 5.5 · `Open` 🟢 2026-09
- [navinsreyas/LLM-Finetune-LegalRisk](https://github.com/navinsreyas/LLM-Finetune-LegalRisk) — Legalrisk 分析器 · `MIT` 🟢 2026-07-24
- [swiss-ai/Apertus-v1.5-70B](https://huggingface.co/swiss-ai/Apertus-v1.5-70B) — Apertus 1.5 70B —— 瑞士 AI Initiative，完全开放（权重 + 数据 + 配方），17T token，262k 上下文，多模态。Apache-2.0；用于瑞士公共部门法律工作，含法院判决翻译 · `Apache` 🟢 2026-09
- [X-LawJapan/xlaw-jp-27b](https://huggingface.co/X-LawJapan/xlaw-jp-27b) — XLaw-JP-27B —— Qwen3.8-27B 底座，混合检索全部日本法令 + 3.1 万判例摘要，自蒸馏 QLoRA，合同 LoRA 适配器，四样本投票。唯一连续三年通过日本法考的开源模型（129/120/… · `Apache` 🟢 2026-10
- [PKU-YuanGroup/ChatLaw](https://github.com/PKU-YuanGroup/ChatLaw) — ChatLaw：A Powerful LLM Tailored for Chinese Legal. 中文法律大模型 · `AGPL` 🟡 2025-01-04
- [FudanDISC/DISC-LawLLM](https://github.com/FudanDISC/DISC-LawLLM) — [中文法律大模型] DISC-LawLLM: an intelligent legal system powered by large language models (LLMs) to provide a wid… · `Py` `Apache` 🟡 2025-05-27
- [irlab-sdu/fuzi.mingcha](https://github.com/irlab-sdu/fuzi.mingcha) — 夫子•明察司法大模型是由山东大学、浪潮云、中国政法大学联合研发，以 ChatGLM 为大模型底座，基于海量中文无监督司法语料与有监督司法微调数据训练的中文司法大模型。该模型支持法条检索、案例分析、三段论推理判决以及… · `Py` `Apache` 🟡 2025-07-30
- [tomasonjo-labs/legal-tech-chat](https://github.com/tomasonjo-labs/legal-tech-chat) — 用 LangChain 从 CUAD 合同中抽取结构化数据、构建知识图谱，并通过 LangGraph agent 查询洞察 · `Nb` `MIT` 🟡 2025-06-03
- [Azure-Samples/ally-legal-assistant](https://github.com/Azure-Samples/ally-legal-assistant) — Ally —— AI 合同助理，基于 Azure OpenAI 的 Word 插件，提供合同分析、实时问答与自动批注 · `JS` 🟡 2025-04-29
- [R-A-J-1-3/Law-Advisor](https://github.com/R-A-J-1-3/Law-Advisor) — 用 LLaMA 3.2（3B）微调的法律顾问，专门协助法律查询 · `Py` `MIT` 🟡 2025-09-27
- [KarlaDSJ/LegalArgumentsLLM](https://github.com/KarlaDSJ/LegalArgumentsLLM) — 探索 LLM 在法律文本论证挖掘标注中的潜力 · `None` 🟡 2025-11-04
- [shimizumarcel/zero-shot-and-semi-supervised-models-for-legal-judgement-classification](https://github.com/shimizumarcel/zero-shot-and-semi-supervised-models-for-legal-judgement-classification) — 面向法律判决分类的零样本与半监督模型 · `None` 🟡 2025-04-30
- [AndrewZhe/lawyer-llama](https://github.com/AndrewZhe/lawyer-llama) — 中文法律LLaMA (LLaMA for Chinese legel domain) · `Py` `Apache` 🔴 2024-08-28
- [ICLRandD/Blackstone](https://github.com/ICLRandD/Blackstone) — 用于非结构化法律文本 NLP 的 spaCy 处理管线与模型 · `Py` `Apache` 🔴 2024-07-16
- [Law-AI/summarization](https://github.com/Law-AI/summarization) — 不同摘要算法在法院判决上的实现 · `Py` 🔴 2022-11-09
- [microsoft/mattercenter](https://github.com/microsoft/mattercenter) — 微软公司法务部（CELA）与 Office 扩展团队合作开发的庭审中心（Matter Center） · `C#` 🔴 2023-07-07
- [Breakend/PileOfLaw](https://github.com/Breakend/PileOfLaw) — 面向法律任务、用于预训练语言模型的数据集 · `Nb` 🔴 2022-06-30
- [Liquid-Legal-Institute/Legal-LLMs-GPTs](https://github.com/Liquid-Legal-Institute/Legal-LLMs-GPTs) — 面向法律的大语言模型与生成式预训练 Transformer · `CC-BY-SA` 🔴 2023-04-13
- [NisaarAgharia/Indian-LawyerGPT](https://github.com/NisaarAgharia/Indian-LawyerGPT) — 用 QLoRA 微调 Falcon-7B 与 LLaMA 2，构建深入理解印度法律的 AI 模型 · `Nb` 🔴 2024-02-04
- [thunlp/TopJudge](https://github.com/thunlp/TopJudge) — TopJudge 源码，用于法律判决预测（LJP） · `MIT` 🔴 2018-08-28
- [CTU-LinguTechies/VN-Law-Advisor](https://github.com/CTU-LinguTechies/VN-Law-Advisor) — 基于越南法律汇编与法规数据库的法律知识检索问答应用 · `TS` `GPL3` 🔴 2024-01-11
- [billvsme/train_law_llm](https://github.com/billvsme/train_law_llm) — ✏️0成本LLM微调上手项目，⚡️一步一步使用colab训练法律LLM，基于microsoft/phi-1_5、chatglm3，包含lora微调，全参微调 · `Nb` 🔴 2023-12-27
- [medelman17/blackstone-api](https://github.com/medelman17/blackstone-api) — Blackstone 是处理长篇非结构化法律文本的 spaCy 模型与库 · `Py` 🔴 2021-01-12
- [suryanshgupta9933/Law-GPT](https://github.com/suryanshgupta9933/Law-GPT) — 基于 Llama-7B-chat、LangChain 与 Streamlit 的印度法聊天机器人 · `Py` `MIT` 🔴 2023-09-24
- [NJU-LegalAI/Legal-ChatGLM](https://github.com/NJU-LegalAI/Legal-ChatGLM) — Legal-ChatGLM: 基于中文法律知识的ChatGLM微调模型 · `None` 🔴 2023-04-28
- [InternLM/InternLM-Law](https://github.com/InternLM/InternLM-Law) — InternLM-Law：开源中文法律大语言模型（COLING 2025） · `Apache` 🔴 2024-05-14
- [Equall/SaulLM-141B-Instruct](https://huggingface.co/Equall/SaulLM-141B-Instruct) — SaulLM 141B —— 在 540B+ 法律 token（法/美）上继续预训练的法律 LLM。最大的开放法律基础模型族，最后更新 2024-07 · `MIT` 🔴 2024-07

## 数据与语料（仅代码）

提供构建法律数据集代码的仓库——法条爬虫、法院爬虫、语料构建。

- [hiddendevj/Crawler_Illegal_Cases_In_China](https://github.com/hiddendevj/Crawler_Illegal_Cases_In_China) — Collection of China illegal cases about web crawler 本项目用来整理所有中国大陆爬虫开发者涉诉与违规相关的新闻、资料与法律法规。致力于帮助在中国大陆工作的爬虫行业从… · `HTML` 🟢 2026-03-12
- [lexifina/global-law](https://github.com/lexifina/global-law) — 把全世界的法律放进一份 git 历史。每个字都可追溯到写下它的法律，任何国家、任何日期 · 🟢 2026-12-07
- [freelawproject/courtlistener](https://github.com/freelawproject/courtlistener) — 可全文检索的法院数据档案库，收录判决书、口头辩论、法官等持续增长的数据 · `Py` 🟢 2026-12-09
- [DevnorsAI/devnors-data-python](https://github.com/DevnorsAI/devnors-data-python) — Devnors Data - Python SDK: 接口,数据API,裁判文书,Legal Case,法律法规,法条,Law Article,企业工商,Company Registry,企业年报,Annual R… · `Py` `MIT` 🟢 2026-09-15
- [Liquid-Legal-Institute/Legal-Text-Analytics](https://github.com/Liquid-Legal-Institute/Legal-Text-Analytics) — 法律文本分析领域的资源、方法与工具精选 · `CC-BY-SA` 🟢 2026-12-07
- [freelawproject/juriscraper](https://github.com/freelawproject/juriscraper) — 抓取美国法院网站元数据的 API · `HTML` `BSD-2-Cl` 🟢 2026-12-08
- [worldwidelaw/legal-sources](https://github.com/worldwidelaw/legal-sources) — 由 Legal Data Hunter agent 维护的开放法律数据采集脚本，覆盖 110+ 国家 · `Py` `AGPL` 🟢 2026-12-09
- [ahmeabd/italia-corpus](https://github.com/ahmeabd/italia-corpus) — 持续更新的意大利立法机读语料库 · `MIT` 🟢 2026-07-18
- [neelguha/legal-ml-datasets](https://github.com/neelguha/legal-ml-datasets) — 用于法律机器学习的数据集与任务合集 · 🟢 2026-04-19
- [DCCouncil/law-xml](https://github.com/DCCouncil/law-xml) — 华盛顿特区法条与法典，XML 格式 · 🟢 2026-12-03
- [RinkeHoekstra/lkif-core](https://github.com/RinkeHoekstra/lkif-core) — LKIF 基础法律概念核心本体 · 🟢 2026-02-23
- [Vaquill-AI/open-india-law](https://github.com/Vaquill-AI/open-india-law) — 开放结构化的印度一手法律数据：最高法院与全部 25 个高等法院的 3,250 万条判决片段 · `TS` `Apache` 🟢 2026-11-17
- [legalize-kr/precedent-kr](https://github.com/legalize-kr/precedent-kr) — 把韩国判例管理为 Git 仓库。每份判例是一个 Markdown 文件，判决日期记为 Git 提交日期 · `None` 🟢 2026-12-09
- [vanga/indian-high-court-judgments](https://github.com/vanga/indian-high-court-judgments) — 抓取印度高等法院判决的代码，数据集通过 AWS 开放数据交换发布 · `Py` 🟢 2026-11-23
- [39la/gitlaw-jp](https://github.com/39la/gitlaw-jp) — 日本立法作为 Git 仓库 · `Py` 🟢 2026-11-13
- [OpenNyAI/Opennyai](https://github.com/OpenNyAI/Opennyai) — OpenNyAI：高效的印度法律文书 NLP 管线 · `Py` `MIT` 🟢 2026-04-01
- [vanga/indian-supreme-court-judgments](https://github.com/vanga/indian-supreme-court-judgments) — 抓取印度最高法院判决的代码，数据集通过 AWS 开放数据交换发布 · `Py` `CC-BY-4.` 🟢 2026-10-14
- [Vaquill-AI/open-us-law](https://github.com/Vaquill-AI/open-us-law) — 开放结构化的美国一手法律语料：500 万+ 条目，涵盖法条、法规、宪法、法院规则等 · `Py` `Apache` 🟢 2026-11-24
- [cc-archive/legaldb](https://github.com/cc-archive/legaldb) — CC 法律数据库：以 Django 网站形式精选的全球判例与学术资料库 · `Py` `MIT` 🟢 2026-02-26
- [cool-japan/legalis](https://github.com/cool-japan/legalis) — Legalis-RS：用 Rust 解析、分析与模拟法律法规的框架 · `Rs` `Apache` 🟢 2026-12-08
- [lttxzmj/chinese-law-corpus](https://github.com/lttxzmj/chinese-law-corpus) — 中国法律法规、司法解释与法院判例的结构化语料，干净 JSON 格式 · 🟢 2026-11-17
- [freelawproject/courtlistener-api-client](https://github.com/freelawproject/courtlistener-api-client) — CourtListener API 客户端 · `BSD-2-Cl` 🟢 2026-12-07
- [maastrichtlawtech/case-law-explorer](https://github.com/maastrichtlawtech/case-law-explorer) — 判例探索器的 CI/CD 配置目录 · `MIT` 🟢 2026-11-27
- [s4nniyusuf/nigerian-legal-corpus](https://github.com/s4nniyusuf/nigerian-legal-corpus) — 尼日利亚法律文本精选语料，含 1999 年宪法、部分法案与拉各斯租赁法 · 🟢 2026-10-16
- [clarvia-org/clarvia-graph](https://github.com/clarvia-org/clarvia-graph) — 开放式后果图谱、全球 1,000 页指南库（196 国、14 种语言）、Ask Clarvia 与立法变更追踪 · `TS` `EUPL-1.2` 🟢 2026-12-10
- [pythonclcoding/Free-Books](https://github.com/pythonclcoding/Free-Books) — 面向编程、Python、数据科学、工程等的合法免费书籍与学习资源精选 · 🟢 2026-08-23
- [javohirmat/uzbek-legal-corpus](https://github.com/javohirmat/uzbek-legal-corpus) — 乌兹别克语法律语料库 · `CC0-1.0` 🟢 2026-11-20
- [lightbluetitan/legaldatasets-py](https://github.com/lightbluetitan/legaldatasets-py) — legaldatasets 包提供精选的法律、刑事司法与政治数据集合 · `GPL3` 🟢 2026-03-09
- [rohitjain-rohitjain/global-case-law-tracker](https://github.com/rohitjain-rohitjain/global-case-law-tracker) — 全球判例追踪器 · `MIT` 🟢 2026-12-06
- [eoin-obrien/courts-service-scraper](https://github.com/eoin-obrien/courts-service-scraper) — 归档已发布书面判决的研究工具 · `MIT` 🟢 2026-07-23
- [harshildarji/openlegaldata](https://github.com/harshildarji/openlegaldata) — 干净开放的 legal data · `MIT` 🟢 2026-05-31
- [johnisanerd/n8n-nodes-google-scholar-case-law-api](https://github.com/johnisanerd/n8n-nodes-google-scholar-case-law-api) — n8n 节点：Google 学术判例 API · `MIT` 🟢 2026-06-18
- [Kroniquedubaboo/eu-ai-act-obligation-evidence-dataset](https://github.com/Kroniquedubaboo/eu-ai-act-obligation-evidence-dataset) — 欧盟 AI 法案开放数据集：把义务映射到应有证据、期限与审计红旗 · `Py` `CC-BY-4.` 🟢 2026-10-27
- [NavodPeiris/Sri-Lanka-Case-Law-Dataset](https://github.com/NavodPeiris/Sri-Lanka-Case-Law-Dataset) — 斯里兰卡判例数据集 · `CC-BY-4.` 🟢 2026-05-01
- [rnckp/opencaselaw-client](https://github.com/rnckp/opencaselaw-client) — OpenCaseLaw Python 客户端 · `MIT` 🟢 2026-12-07
- [zararogers338-hash/Night-Cruise-Chinese-Legal-Corpus-](https://github.com/zararogers338-hash/Night-Cruise-Chinese-Legal-Corpus-) — 夜航星中国法学公开文本清洗语料｜Night Cruise Chinese Legal Corpus · 🟢 2026-05-28
- [advocatebhatnagar/the-legal-stack](https://github.com/advocatebhatnagar/the-legal-stack) — 面向印度法律体系的开源工具、数据集、模型与资源精选 · 🟢 2026-07-27
- [dacheah/aml-sanctions-law-corpus](https://github.com/dacheah/aml-sanctions-law-corpus) — 反洗钱/反恐融资与金融制裁法律语料（澳、英、美、欧盟 v1） · 🟢 2026-10-15
- [rnanda17/bluelab-corpus](https://github.com/rnanda17/bluelab-corpus) — 关于海洋遗传资源及其获取与惠益分享的九部国际与欧盟法律文书精选语料 · 🟢 2026-10-11
- [isaacus-dev/open-australian-legal-corpus-creator](https://github.com/isaacus-dev/open-australian-legal-corpus-creator) — 用于创建和更新“开放澳大利亚法律语料库”的代码——首个也是唯一的多法域开放语料库 · `Py` `MIT` 🟡 2025-05-26
- [courtsbr/JurisMiner](https://github.com/courtsbr/JurisMiner) — 司法判决挖掘工具 · `R` 🟡 2025-07-16
- [allenai/s2orc](https://github.com/allenai/s2orc) — S2ORC —— Semantic Scholar 开放研究语料库：8100 万+ 全文论文（JSON），广泛用于法律与科学检索 · `Py` 🔴 2024-04-26
- [The-Atticus-Project/cuad](https://github.com/The-Atticus-Project/cuad) — CUAD（NeurIPS 2021）——510 份合同、41 类条款上的 13,000+ 专家标注，合同审查的标准基准 · `Py` 🔴 2023-07-13
- [wangxupeng/2019Legal-AI-Challenge-Legal-Case-Element-Recognition-solution](https://github.com/wangxupeng/2019Legal-AI-Challenge-Legal-Case-Element-Recognition-solution) — 本次竞赛的参赛方案，与 Jiang Yan、Guan Shuicheng 合作完成 · `Py` 🔴 2024-11-06
- [Liquid-Legal-Institute/Legal-Ontologies](https://github.com/Liquid-Legal-Institute/Legal-Ontologies) — 法律数据模式与本体领域的资源、方法与工具精选 · `CC-BY-SA` 🔴 2024-03-30
- [harvard-lil/capstone](https://github.com/harvard-lil/capstone) — 判例访问项目（CAP）——把 690 万份美国法院判决转为结构化数据的脚本 · `HTML` `MIT` 🔴 2024-09-10
- [yinhao0214/pkulaw_spider](https://github.com/yinhao0214/pkulaw_spider) — 爬取北大法宝网http://www.pkulaw.cn/Case/ · `Py` 🔴 2018-06-10
- [elenanereiss/Legal-Entity-Recognition](https://github.com/elenanereiss/Legal-Entity-Recognition) — 德语法律文书命名实体识别数据集 · `Py` 🔴 2022-10-19
- [thunlp/LEVEN](https://github.com/thunlp/LEVEN) — ACL2022 Findings 论文“LEVEN：大规模中文法律事件检测数据集”的代码与数据 · `Py` 🔴 2023-08-04
- [Legal-NLP-EkStep/legal_NER](https://github.com/Legal-NLP-EkStep/legal_NER) — OpenNyAI：开发开源软件与数据集，推动 AI 驱动的法律解决方案 · `Py` `Apache` 🔴 2024-05-15
- [reglab/casehold](https://github.com/reglab/casehold) — Zheng 与 Guha 等人 2021 年论文《预训练何时有用？评估法律领域的自监督学习》的代码仓库 · `Py` `Apache` 🔴 2023-03-27
- [ELS-RD/anonymisation](https://github.com/ELS-RD/anonymisation) — 基于 Flair 嵌入的法国法律案件匿名化 · `Py` `Apache` 🔴 2020-12-09
- [china-ai-law-challenge/CAIL2018](https://github.com/china-ai-law-challenge/CAIL2018) — 该项目为 CAIL2018 的代码和模型提交说明。 · `Py` `MIT` 🔴 2020-05-07
- [trusthlt/mining-legal-arguments](https://github.com/trusthlt/mining-legal-arguments) — 挖掘法院判决中的法律论证——数据与软件 · `Py` `Apache` 🔴 2023-05-15
- [regardscitoyens/the-law-factory](https://github.com/regardscitoyens/the-law-factory) — 法律工厂（La Fabrique de la Loi） · `AGPL` 🔴 2020-11-20
- [FiscalNote/BillSum](https://github.com/FiscalNote/BillSum) — 美国法案摘要语料库 · `Py` 🔴 2023-08-14
- [harvard-lil/cap-examples](https://github.com/harvard-lil/cap-examples) — 开始使用 case.law 的示例 · `Nb` `MIT` 🔴 2022-09-13
- [iliaschalkidis/LegalCrawler](https://github.com/iliaschalkidis/LegalCrawler) — LegalCrawler：自动抓取英文法律语料的工具 · `Py` 🔴 2022-08-18
- [civictech-India/Indian-Law-Penal-Code-Json](https://github.com/civictech-India/Indian-Law-Penal-Code-Json) — 印度法律、印度法案、刑法典的 JSON 格式数据 · `None` 🔴 2021-06-10
- [multilexsum/dataset](https://github.com/multilexsum/dataset) — Multi-LexSum：美国民权诉讼的摘要式数据集 · `Nb` 🔴 2022-12-15

## 基准与评测

法律 AI 的评测集、基准与 rubric。

- [harveyai/harvey-labs](https://github.com/harveyai/harvey-labs) — 用于评估和提升 agent 处理法律工作能力的基准 · `Py` `MIT` 🟢 2026-12-09
- [HazyResearch/legalbench](https://github.com/HazyResearch/legalbench) — 对基础模型法律推理能力进行评测的开放科学项目 · `Py` 🟢 2026-03-30
- [HKUST-KnowComp/NewtonBench](https://github.com/HKUST-KnowComp/NewtonBench) — NewtonBench：评测 LLM agent 科学定律发现泛化能力的基准（ICLR 2026） · `Py` `MIT` 🟢 2026-02-27
- [prinz-ai/prinzbench](https://github.com/prinz-ai/prinzbench) — prinzbench —— 私有基准，按 LLM 开展法律研究与分析、定位法源的能力排名 · 🟢 2026-11-28
- [XMUDeepLIT/LegalGraphRAG](https://github.com/XMUDeepLIT/LegalGraphRAG) — LegalGraphRAG：用于可靠法律推理的多 agent 图谱检索增强生成（ACL'26 Main）官方代码 · `Py` 🟢 2026-10-31
- [notch776/law_rag_system](https://github.com/notch776/law_rag_system) — 企业法 agent 系统，采用创新的检索与上下文策略 · `Py` 🟢 2026-06-28
- [param20h/PDF-Assistant-RAG](https://github.com/param20h/PDF-Assistant-RAG) — PDF-Assistant-RAG：完整的生产级 AI 文档助理，可上传复杂 PDF、财务报告等 · `Py` `MIT` 🟢 2026-08-19
- [russellbrenner/jurisd](https://github.com/russellbrenner/jurisd) — jurisd：面向澳新法律的开放、本地优先的研究与起草工作台 · `TS` `Apache` 🟢 2026-12-09
- [isaacus-dev/mleb](https://github.com/isaacus-dev/mleb) — 在海量法律嵌入基准（MLEB）上评测嵌入模型的代码 · `Py` `MIT` 🟢 2026-12-06
- [LEXam-Benchmark/LEXam](https://github.com/LEXam-Benchmark/LEXam) — 在 LEXam 上评测 LLM 的代码——评估 AI 系统法律推理能力的综合基准（ICLR） · `Py` `Apache` 🟢 2026-01-30
- [Vaquill-AI/open-legal-answer-benchmark](https://github.com/Vaquill-AI/open-legal-answer-benchmark) — 美国法律回答质量的开放可复现基准：经验证的题目、标准库评分器与任何人可复算的结果 · `Py` `MIT` 🟢 2026-09-06
- [beita6969/JusticeAxis](https://github.com/beita6969/JusticeAxis) — JusticeAxis —— 18 国 256 个多模态刑事案件的判例推理基准（规则适用 vs 无依据的自由裁量） · `MIT` 🟢 2026-10-25
- [mjyanna/legal-ai-data](https://github.com/mjyanna/legal-ai-data) — 法律 AI 数据集与基准精选，含数据结构、任务类型、评测方法与链接 · 🟢 2026-11-10
- [alshehriamal1994/uk-statute-retrieval](https://github.com/alshehriamal1994/uk-statute-retrieval) — 面向英国法条检索的神经重排序 · `MIT` 🟢 2026-06-07
- [raghavpli515/Legal-contract-LLM-fine-tuning-with-evaluation](https://github.com/raghavpli515/Legal-contract-LLM-fine-tuning-with-evaluation) — 法律合同 LLM：QLoRA 微调与前后评估对比 · `None` 🟢 2026-10-06
- [SamirWagle/Retrieval-Augmented-Generation-Framework-for-the-Nepali-Legal-Domain-Question-Answering](https://github.com/SamirWagle/Retrieval-Augmented-Generation-Framework-for-the-Nepali-Legal-Domain-Question-Answering) — 面向尼泊尔法律领域问答的 RAG 框架 · `None` 🟢 2026-03-11
- [Sergey-Kit/hybrid-retrieval-over-russian-tax-law](https://github.com/Sergey-Kit/hybrid-retrieval-over-russian-tax-law) — P3 —— 俄罗斯税法混合检索 · 🟢 2026-10-28
- [coastalcph/lex-glue](https://github.com/coastalcph/lex-glue) — LexGLUE：英文法律语言理解基准数据集 · `Py` 🟡 2025-07-23
- [THUIR/LeCaRDv2](https://github.com/THUIR/LeCaRDv2) — 大规模中文法律案例检索数据集 · `MIT` 🟡 2024-12-29
- [nguyenthai-duong/Deploying-RAG-on-Kubernetes-with-Jenkins-for-Legal-Document-Retrieval](https://github.com/nguyenthai-duong/Deploying-RAG-on-Kubernetes-with-Jenkins-for-Legal-Document-Retrieval) — 在混合 GCP 架构上构建并部署可扩展的 LLM 检索 API，含完整 CI/CD、IaC 与监控 · `Nb` 🟡 2025-08-10
- [AbhaySingh71/AI-Lawyer-RAG-with-Deepseek](https://github.com/AbhaySingh71/AI-Lawyer-RAG-with-Deepseek) — AI Lawyer：基于 DeepSeek、Ollama RAG 与 LangChain 的智能推理法律助理 · `Py` `MIT` 🟡 2025-07-15
- [CSHaitao/LexRAG](https://github.com/CSHaitao/LexRAG) — 多轮法律咨询对话中的 RAG 评测 · `Py` 🟡 2025-03-03
- [open-compass/LawBench](https://github.com/open-compass/LawBench) — 评测大语言模型法律知识能力的基准 · `Py` `Apache` 🔴 2023-11-13
- [myx666/LeCaRD](https://github.com/myx666/LeCaRD) — 中文法律案例检索数据集 · `Py` `MIT` 🔴 2024-01-02
- [harvard-lil/olaw](https://github.com/harvard-lil/olaw) — AI + 法律 API：面向法律 AI 用户体验研究的、基于工具的 RAG 工作台 · `JS` `MIT` 🔴 2024-10-29
- [bukosabino/justicio](https://github.com/bukosabino/justicio) — 基于西班牙官方公报（BOE）法律数据的检索式助理 · `HTML` `MIT` 🔴 2024-07-17
- [CSHaitao/LexEval](https://github.com/CSHaitao/LexEval) — LexEval：法律领域大语言模型综合评测基准 · `Py` `MIT` 🔴 2024-10-30
- [lixx21/legal-document-assistant](https://github.com/lixx21/legal-document-assistant) — 用于查询法律文档的 RAG 应用 · `Nb` 🔴 2024-09-08
- [Dai-shen/LAiW](https://github.com/Dai-shen/LAiW) — LAiW：中文法律大语言模型基准 · `Py` `MIT` 🔴 2024-07-03
- [TilmanLudewigtHaufe/GraphAugmented-Legal-RAG](https://github.com/TilmanLudewigtHaufe/GraphAugmented-Legal-RAG) — 从非结构化法律文本构建知识图谱，并用于图谱增强的 RAG · `Py` 🔴 2024-09-22

## MCP 服务器

把法律数据与工具暴露给任意支持 MCP 的 agent 的服务器。

- [chrisryugj/korean-law-mcp](https://github.com/chrisryugj/korean-law-mcp) — MCP 服务器：AI 从法制处原文检索法令与判例，并核验引用出处 · `TS` `MIT` 🟢 2026-12-09
- [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) — Devnors Data - MCP Server: MCP,Model Context Protocol,Claude,Cursor,WorkBuddy,接口,数据API,裁判文书,Legal Case,法律法规… · `Py` `MIT` 🟢 2026-09-15
- [openaccountants/openaccountants](https://github.com/openaccountants/openaccountants) — 面向 AI 的开放税务技能：2,000+ 技能，覆盖 190+ 国家和地区，每个数字都引用法条。可用于 ChatGPT、Claude 等 · `HTML` `AGPL` 🟢 2026-12-09
- [aa0101181514/tw-legal-rag](https://github.com/aa0101181514/tw-legal-rag) — Dr.Legal 法律偵探的台灣法律 MCP 伺服器與 CLI：檢索 2,289 萬筆裁判書、現行法條、行政函釋及勞動裁決，支援全文調閱、審級關聯與引用查核。 · `Py` 🟢 2026-12-08
- [ilhamfp/pasal](https://github.com/ilhamfp/pasal) — Pasal.id —— 首个开放的 AI 原生印尼法律平台。MCP 服务器 + REST API + Web 应用，让 AI 获得有依据的法律数据访问 · `TS` `AGPL` 🟢 2026-03-01
- [lawchat-oss/mcp-taiwan-legal-db](https://github.com/lawchat-oss/mcp-taiwan-legal-db) — 台灣司法院判決 + 全國法規資料庫 MCP server · Query Taiwan legal data from any MCP AI agent · `Py` `MIT` 🟢 2026-10-21
- [AI-WorkDeck/aiworkdeck](https://github.com/AI-WorkDeck/aiworkdeck) — Open-source AI workspace for legal & document work: native Word tracked changes, linked sources, Git histor… · `JS` `AGPL` 🟢 2026-12-09
- [duhu2000/dsh-mcp-connector](https://github.com/duhu2000/dsh-mcp-connector) — DeepSeek Harness 的 MCP 连接器：连接企业、金融、法律、专利与研究数据的数据市场 · `JS` `MIT` 🟢 2026-12-09
- [ThomasMoreAI/legal-skills-open](https://github.com/ThomasMoreAI/legal-skills-open) — 面向 MCP 兼容 agent 的开放法律 AI 技能库（SKILL.md）——18,000+ 技能、54 个法域、410+ 插件 · `Py` `Apache` 🟢 2026-10-12
- [akunikkola/claude-for-legal-finland](https://github.com/akunikkola/claude-for-legal-finland) — 面向芬兰法律工作的开源 Claude 技能与插件 · `JS` `MIT` 🟢 2026-10-11
- [crane-in-clear-sky/WorkWit-AI-Agent](https://github.com/crane-in-clear-sky/WorkWit-AI-Agent) — WorkWit —— 自托管、开源（MIT）的企业 AI agent 平台，用于办公自动化，内置合同审查 · `Py` 🟢 2026-08-27
- [ZongziForu/cn-law-hub](https://github.com/ZongziForu/cn-law-hub) — 中国法条与法律法规检索 Agent Skill｜Chinese legal research Agent Skill for retrieving and verifying Chinese laws from o… · `Py` `Apache` 🟢 2026-10-15
- [UpstageAI/korean-tax-calc-mcp](https://github.com/UpstageAI/korean-tax-calc-mcp) — 韩国税务计算 MCP 服务器：企业税、所得税、增值税、非居民预扣税、外籍劳工单一税等 · `Py` `MIT` 🟢 2026-12-04
- [ayunis-core/ayunis-legal-mcp](https://github.com/ayunis-core/ayunis-legal-mcp) — 面向德国法典的 MCP 服务器 · `Py` `MIT` 🟢 2026-11-08
- [i-dot-ai/lex](https://github.com/i-dot-ai/lex) — 面向 AI agent 与研究者的英国法律 API · `Py` `MIT` 🟢 2026-12-06
- [jonashertner/opencaselaw](https://github.com/jonashertner/opencaselaw) — 开放瑞士法律语料 + MCP 服务器：100 万+ 法院判决（1875 年至今）、2.4 万部法律、1000 万条引证图谱、45 个 MCP 工具 · `Py` `MIT` 🟢 2026-12-09
- [mazulo/leis-mcp](https://github.com/mazulo/leis-mcp) — MCP 服务器：在 Claude 及任意 AI 助手中检索并引用巴西立法，提供 120 万+ 条法律原文 · `Py` `MIT` 🟢 2026-12-07
- [JustVugg/judicex](https://github.com/JustVugg/judicex) — 面向有据可依的法律起草、事项分析与可验证答案的开源法律 AI 工作台 · `Py` `Apache` 🟢 2026-05-16
- [Mahender22/legal-mcp](https://github.com/Mahender22/legal-mcp) — 首个全面的美国法律 MCP 服务器——为 AI 助手提供判例、引证、案件管理与法院文件 · `Py` `MIT` 🟢 2026-06-19
- [open-agreements/open-agreements](https://github.com/open-agreements/open-agreements) — 开放的一手资料美国法律内容——实务指南、50 州调研、审阅清单与标准协议 · `TS` `Apache` 🟢 2026-12-09
- [msmahdinejad/iran-bourse-mcp](https://github.com/msmahdinejad/iran-bourse-mcp) — MCP 服务器：为 AI agent 提供德黑兰证券交易所与 Codal 的完整数据 · `Py` `MIT` 🟢 2026-12-02
- [fedec65/bettercallclaude](https://github.com/fedec65/bettercallclaude) — 为瑞士法律从业者打造的 Claude Cowork Desktop 强力插件 · `JS` `AGPL` 🟢 2026-11-28
- [agentic-ops/legal-mcp](https://github.com/agentic-ops/legal-mcp) — 面向法律工作流的综合 MCP 服务器——正在寻找法律专业人士合作案例研究 · `Py` `AGPL` 🟢 2026-07-17
- [LexCraft-IT/mcp-legal-it](https://github.com/LexCraft-IT/mcp-legal-it) — 面向意大利法律的 MCP 服务器 + 插件 · `Apache` 🟢 2026-12-02
- [veronica-builds/emilie](https://github.com/veronica-builds/emilie) — 瑞士主权法律 AI。Mike 的分支，扩展了 MCP 客户端与本地模型支持（Apertus），以 Emilie K 命名 · `TS` `AGPL` 🟢 2026-08-25
- [georgejeffers/uk-case-law-mcp-server](https://github.com/georgejeffers/uk-case-law-mcp-server) — 英国判例 MCP 服务器 · 🟢 2025-12-28
- [Ansvar-Systems/EU_compliance_MCP](https://github.com/Ansvar-Systems/EU_compliance_MCP) — 面向欧盟合规的 MCP 服务器 · `TS` `Apache` 🟢 2026-07-22
- [scvcoder/korean-law-alio-mcp](https://github.com/scvcoder/korean-law-alio-mcp) — 检索、比较、分析国家法制信息中心与 ALIO 公共机构内部规定的 MCP · `MIT` 🟢 2026-09-13
- [numikel/law-scrapper-mcp](https://github.com/numikel/law-scrapper-mcp) — 面向波兰法律的分析式 MCP 服务器——从 Sejm API 访问波兰法案 · `Py` `MIT` 🟢 2026-12-09
- [paulieb89/uk-legal-mcp](https://github.com/paulieb89/uk-legal-mcp) — 由 BOUCH 维护的英国法律 MCP：私有托管、定制工具与部署 · `MIT` 🟢 2026-11-19
- [brunoflma/jurisprudenciaia-mcp](https://github.com/brunoflma/jurisprudenciaia-mcp) — 巴西判例 AI（JurisprudênciaIA）MCP · `None` 🟢 2026-11-20
- [matematicsolutions/patron](https://github.com/matematicsolutions/patron) — 面向律所的本地优先 AI 工作台：案卷留在本机，本地或自选云模型，哈希链审计 · `TS` `AGPL` 🟢 2026-11-16
- [Travis-Prall/court-listener-mcp](https://github.com/Travis-Prall/court-listener-mcp) — CourtListener ++ MCP 服务器 · `Py` 🟢 2026-11-26
- [aaked-app/aakd](https://github.com/aaked-app/aakd) — 开源、可自托管的 AI 原生合同全生命周期管理（CLM） · `TS` `AGPL` 🟢 2026-09-10
- [THUboran/china-law-mcp](https://github.com/THUboran/china-law-mcp) — 中国法律条文 MCP 服务器 · 让 AI 引用法条不再编造 · `MIT` 🟢 2026-11-03
- [Vaquill-AI/vaquill-mcp](https://github.com/Vaquill-AI/vaquill-mcp) — 面向 Vaquill 法律研究 API 的 MCP 服务器，覆盖美国联邦 + 50 州法律 · `Py` `MIT` 🟢 2026-12-10
- [DefendTheDisabled/courtlistener-mcp](https://github.com/DefendTheDisabled/courtlistener-mcp) — CourtListener MCP 服务器 · `MIT` 🟢 2026-03-07
- [alperu/soundsuite](https://github.com/alperu/soundsuite) — 面向法律案件管理的本地优先 AI 文档智能：14 个 MCP 工具、语义检索、OCR 与草稿编辑器 · `TS` 🟢 2026-11-20
- [matematicsolutions/br-eli-mcp](https://github.com/matematicsolutions/br-eli-mcp) — 面向巴西法律的 MCP 服务器——8 个无需密钥的开放数据 API：议会法案、DataJud CNJ、STJ、TST 等 · `Py` `Apache` 🟢 2026-11-21
- [Vaquill-AI/courtlistener-mcp](https://github.com/Vaquill-AI/courtlistener-mcp) — CourtListener MCP 服务器 · `MIT` 🟢 2026-09-06
- [cyanheads/courtlistener-mcp-server](https://github.com/cyanheads/courtlistener-mcp-server) — @cyanheads/courtlistener-mcp-server · `Apache` 🟢 2026-11-21
- [saidsurucu/yargi-mcp](https://github.com/saidsurucu/yargi-mcp) — 面向土耳其法律数据库的 MCP 服务器 · 🟢 2026-10-28
- [duhu2000/qcc-mcp-legal-oauth](https://github.com/duhu2000/qcc-mcp-legal-oauth) — 企查查法律数据 MCP OAuth 插件（DeepSeek Harness） · `MIT` 🟢 2026-11-09
- [Vaquill-AI/integrations](https://github.com/Vaquill-AI/integrations) — Vaquill 的 MCP 服务器与集成——CourtListener、CanLII、聊天机器人、Slack、Discord、WordPress 等 · `JS` 🟢 2026-09-06
- [Ansvar-Systems/French-law-mcp](https://github.com/Ansvar-Systems/French-law-mcp) — 面向法国立法（民法典、刑法典、劳动法典）的 MCP 服务器 · `TS` `Apache` 🟢 2026-07-07
- [cyanheads/finland-law-mcp-server](https://github.com/cyanheads/finland-law-mcp-server) — @cyanheads/finland-law-mcp-server · `Apache` 🟢 2026-12-07
- [directcase/legal-mcp](https://github.com/directcase/legal-mcp) — 面向国内法与欧盟法的法律 MCP 服务器：DirectCase 法律检索 · `Apache` 🟢 2026-12-04
- [DrBaher/compare-cli](https://github.com/DrBaher/compare-cli) — 两份合同版本之间的条款感知漂移检测——签署前的一道闸门，适用于法律团队与 agent 管线 · `JS` `MIT` 🟢 2026-08-03
- [eoylab/jftc-actions](https://github.com/eoylab/jftc-actions) — 公正取引委員会の排除措置命令・取適法勧告のデータセットと MCP サーバー。361件・全件に出典URL。違反の判定はしない。 · `JS` `MIT` 🟢 2026-11-18
- [matematicsolutions/mcp-eu-compliance](https://github.com/matematicsolutions/mcp-eu-compliance) — 欧盟法律离线 MCP 语料库（经本地 SQLite FTS5 存 EUR-Lex 全文，零 LLM 原文检索） · `TS` `MIT` 🟢 2026-10-13
- [matematicsolutions/mcp-eu-sparql](https://github.com/matematicsolutions/mcp-eu-sparql) — 面向欧盟立法与 5.7 万+ 欧盟法院判决的 MCP 服务器（经 Publications Office SPARQL 端点） · `TS` `MIT` 🟢 2026-10-13
- [nulegal-startup/recht-mcp](https://github.com/nulegal-startup/recht-mcp) — 面向德国法律的 MCP 服务器：联邦法律法规与州法 · `AGPL` 🟢 2026-11-01
- [pakistancaselaw/pakistan-case-law-mcp](https://github.com/pakistancaselaw/pakistan-case-law-mcp) — 巴基斯坦判例 MCP 服务器 · `MIT` 🟢 2026-11-04
- [CSOAI-ORG/cobol-bridge-mcp](https://github.com/CSOAI-ORG/cobol-bridge-mcp) — 把大型机记录映射为 AI 治理证据——欧盟 AI 法案第 12 条审计 + Ed25519 签名 · `Py` `MIT` 🟢 2026-11-16
- [DrBaher/contract-ops-mcp](https://github.com/DrBaher/contract-ops-mcp) — 一个 MCP 服务器驱动整套合同运维 CLI ——连接一次，把九个本地优先 CLI 当 agent 工具用 · `JS` `MIT` 🟢 2026-07-16
- [DrBaher/sign-cli](https://github.com/DrBaher/sign-cli) — 面向 agent 的电子签名 CLI。完全离线的 PAdES（PKCS#7）签名器，无需注册；也支持托管服务商 · `TS` `MIT` 🟢 2026-07-13
- [eoylab/keihyo-cases](https://github.com/eoylab/keihyo-cases) — 景品表示法の措置命令・課徴金納付命令のデータセットと MCP サーバー / Machine-readable dataset of Japanese advertising-law enforcement acti… · `JS` `MIT` 🟢 2026-11-18
- [jurisatlas/cz-legal-mcp](https://github.com/jurisatlas/cz-legal-mcp) — ← 全部 JurisAtlas 法域 · 统一多国安装器 · 交互式安装指南 · `MIT` 🟢 2026-12-01
- [jurisatlas/pl-legal-mcp](https://github.com/jurisatlas/pl-legal-mcp) — ← 全部 JurisAtlas 法域 · 统一多国安装器 · 交互式安装指南 · `MIT` 🟢 2026-12-01
- [jurisatlas/pt-legal-mcp](https://github.com/jurisatlas/pt-legal-mcp) — ← 全部 JurisAtlas 法域 · 统一多国安装器 · 交互式安装指南 · `MIT` 🟢 2026-12-01
- [kvasir-legal/kvasir-mcp](https://github.com/kvasir-legal/kvasir-mcp) — 面向德、奥、瑞士与欧盟法律的可验证 MCP 服务器——对照官方文本解析、检索并核验引证 · 🟢 2026-11-24
- [yoda-digital/mcp-cerebra-legal-server](https://github.com/yoda-digital/mcp-cerebra-legal-server) — Cerebra 法律 MCP 服务器 · `TS` 🟡 2025-03-24
- [khizar-anjum/courtlistener-mcp](https://github.com/khizar-anjum/courtlistener-mcp) — 面向 CourtListener 的 MCP · `TS` `MIT` 🟡 2025-09-08

## Agent 技能与提示词包

封装法律流程的可复用 SKILL.md / 提示词包。

- [zubair-trabzada/ai-legal-claude](https://github.com/zubair-trabzada/ai-legal-claude) — Claude Code 的 AI 法律助理技能 · `Py` 🟢 2026-03-27
- [evolsb/claude-legal-skill](https://github.com/evolsb/claude-legal-skill) — AI 合同审查技能：CUAD 风险识别、市场基准对比、律师可直接使用的红线建议。兼容 Claude 等 · `MIT` 🟢 2026-07-23
- [shawnpang/startup-founder-skills](https://github.com/shawnpang/startup-founder-skills) — 面向科技创业者的 AI agent 技能——融资、销售、产品、招聘、工程、法律、运营和增长 · `MIT` 🟢 2026-03-16
- [nevillegrech/gigahorse-toolchain](https://github.com/nevillegrech/gigahorse-toolchain) — 以太坊智能合约的二进制提升与分析框架 · `HTML` 🟢 2026-12-09
- [CSlawyer1985/contract-review-pro](https://github.com/CSlawyer1985/contract-review-pro) — 专业合同审核 Skill，基于合同审核方法论体系构建，中国法律人适用 · `Py` 🟢 2026-08-14
- [rohasnagpal/legal-ai-skills](https://github.com/rohasnagpal/legal-ai-skills) — 90 秒搭建一个 AI 驱动的全服务律所 · `JS` `MIT` 🟢 2026-12-07
- [CSlawyer1985/china-lawyer-analyst](https://github.com/CSlawyer1985/china-lawyer-analyst) — 中国律师分析技能 · `None` 🟢 2026-02-02
- [apiotrowski-afk/commercial-legal-pl](https://github.com/apiotrowski-afk/commercial-legal-pl) — 波兰商事法律 · `Apache` 🟢 2026-12-06
- [MiaoQichuan/new-litigation-visualization](https://github.com/MiaoQichuan/new-litigation-visualization) — 把法律画出来 · Make the Law Visible · `AGPL` 🟢 2026-12-07
- [zh-xx/legal-assistant-skills](https://github.com/zh-xx/legal-assistant-skills) — 面向法律工作的 AI 助理技能。兼容 Claude Code、Codex 等平台 · `Py` `Apache` 🟢 2026-04-18
- [Golden2002/legal-research-skill](https://github.com/Golden2002/legal-research-skill) — 本项目提供一套专业的法律检索 Agent Skill，可用于 Cursor、Claude Code、OpenCode 等 AI 编程工具。无论是非法律专业人士需要了解法律知识，还是法律从业者进行法律检索，都能提供系… · `Py` `MIT` 🟢 2026-08-28
- [xiaodingfeng/contract-review](https://github.com/xiaodingfeng/contract-review) — Contract Review 是一个面向中文合同审查场景的 Web 应用。系统支持合同上传、AI 预分析、审查点配置、OnlyOffice 在线预览编辑、知识库检索、裁判文书增强、智能问答和受控联网搜索。【 Ch… · `JS` `MIT` 🟢 2026-08-05
- [usyd-blockchain/vandal](https://github.com/usyd-blockchain/vandal) — 以太坊智能合约字节码的静态程序分析框架 · `Py` `BSD-3-Cl` 🟢 2026-04-13
- [he-yufeng/ContractGuard](https://github.com/he-yufeng/ContractGuard) — 上传任意合同 → 几秒内得到红旗条款、不公平条款与白话解释 · `MIT` 🟢 2026-10-22
- [AlphaMao1/AlphaMao_Skills](https://github.com/AlphaMao1/AlphaMao_Skills) — 可直接使用的 AI agent 技能：正式合同审查、创作者追踪、结构化思考、多周学习、UI 等 · `Py` `MIT` 🟢 2026-12-08
- [pa1nrui1/legal-skills](https://github.com/pa1nrui1/legal-skills) — 面向 AI agent 的中文法律工作流技能 · `Py` `MIT` 🟢 2026-07-03
- [paveldevyatov/refund-anything-ai-prompt](https://github.com/paveldevyatov/refund-anything-ai-prompt) — AI 提示词与 agent 技能，帮你把钱要回来——订阅、数字购买、预订。先礼后兵 · `MIT` 🟢 2026-10-06
- [wesky820/china-law-case-analysis-skills](https://github.com/wesky820/china-law-case-analysis-skills) — 通过类案裁判方法和案例库，形成中国法律类案分析skills · 🟢 2026-07-30
- [Vaquill-AI/ms-word-addin](https://github.com/Vaquill-AI/ms-word-addin) — Word 插件形式的开源法律 AI 助理——合同审查、playbook、起草与法律研究任务面板 · `TS` `Apache` 🟢 2026-10-01
- [sboghossian/master-claude-for-legal](https://github.com/sboghossian/master-claude-for-legal) — 面向法律团队使用 Claude 的主技能包 · 🟢 2026-05-18
- [bcefghj/multi-agent-contract-review](https://github.com/bcefghj/multi-agent-contract-review) — 多Agent智能合同审查系统 Python/Java/Go · `Py` `Apache` 🟢 2026-04-05
- [yuc16/PatentRadar](https://github.com/yuc16/PatentRadar) — 输入一个专利公开号，输出一份竞品侵权分析报告——内容包括：逐项技术特征对比表、可点击的公开证据 URL、以及“还缺什么证据 / 下一步去哪查”的可执行建议。 · `None` 🟢 2026-08-29
- [NEU-ZHA/legal-ai-skills](https://github.com/NEU-ZHA/legal-ai-skills) — 面向北大法宝、引证与 DOCX 工作流的开源法律 AI agent 技能 · `Py` `MIT` 🟢 2026-11-25
- [borghei/AI-Skills-German-Law](https://github.com/borghei/AI-Skills-German-Law) — 面向德国法律实务与欧盟合规的 AI 技能 · `HTML` 🟢 2026-12-03
- [lsj4232/KR_PATENT_SKILL](https://github.com/lsj4232/KR_PATENT_SKILL) — 辅助韩国专利撰写实务的 24 个 Agent 技能与文档、附图工具 · `MIT` 🟢 2026-11-20
- [evolsb/legal-redline-tools](https://github.com/evolsb/legal-redline-tools) — 从合同审查生成带修订痕迹的 Word 文档与红线 PDF——律师真正会发出去的那种交付物 · `Py` `MIT` 🟢 2026-07-23
- [kimlawtech/korean-contracts](https://github.com/kimlawtech/korean-contracts) — 面向韩国经营者的 AI 合同自动起草工具 · 🟢 2026-08-29
- [vivy-yi/Greater-China-Legal](https://github.com/vivy-yi/Greater-China-Legal) — Greater China Legal Agent Skills — 大中华区法律智能体Skill体系，基于Anthropic claude-for-legal适配，支持中国大陆/香港/澳门/台湾/新加坡，覆盖30… · 🟢 2026-08-20
- [harvard-lil/lawskills-hub](https://github.com/harvard-lil/lawskills-hub) — 面向法律教育的 AI agent 技能合集 · `HTML` 🟢 2026-10-16
- [betobetico/claude-para-abogados](https://github.com/betobetico/claude-para-abogados) — 面向西班牙法律的 AI 法律 agent——把 Anthropic 的 claude-for-legal 适配到西班牙法体系 · `Py` `Apache` 🟢 2026-09-30
- [CSlawyer1985/legal-skillhub](https://github.com/CSlawyer1985/legal-skillhub) — ⚖️ Legal SkillHub · 法律 Skill 聚合站 · `None` 🟢 2026-09-23
- [CSlawyer1985/excellent-judgment-doc-skill](https://github.com/CSlawyer1985/excellent-judgment-doc-skill) — 专业的裁判文书生成与质量评判辅助工具 · `None` 🟢 2026-02-08
- [lowtidebuild/contract-review](https://github.com/lowtidebuild/contract-review) — 合同审查 Agent · `Py` `Apache` 🟢 2026-07-24
- [codearranger/claude-legal](https://github.com/codearranger/claude-legal) — Claude Code / Cowork 的美国法院文书准备插件市场，按州组织，一州一插件 · 🟢 2026-10-10
- [yxk-lawyer/litigation-prep-skill-cn](https://github.com/yxk-lawyer/litigation-prep-skill-cn) — 中国企业诉讼案件指南 · `None` 🟢 2026-06-13
- [autodevx/legal-skills](https://github.com/autodevx/legal-skills) — 面向巴西法律业务的 AI 技能 · `MIT` 🟢 2026-10-23
- [AniketTati/draft-legal](https://github.com/AniketTati/draft-legal) — Ironclad + Harvey 的开源替代方案 · 🟢 2026-10-02
- [lilialla/legal-document-format-skill](https://github.com/lilialla/legal-document-format-skill) — 把 Word 模板交给 Claude Code、Codex 或兼容 Agent，让 AI 按模板生成、批处理并校验法律文书。 · `MIT` 🟢 2026-05-29
- [andy-viera/contractorsUy](https://github.com/andy-viera/contractorsUy) — 简化软件开发者从受雇到独立承包过渡的工具 · `GPL3` 🟢 2026-03-01
- [maiconfuhr/direito-familiar-imobiliario](https://github.com/maiconfuhr/direito-familiar-imobiliario) — 面向 Claude Code 的技能：用通俗语言指导外行处理巴西不动产法律问题 · `Py` 🟢 2026-05-23
- [falltwo/Contract-compliance-agent](https://github.com/falltwo/Contract-compliance-agent) — 合同合规 Agent · `MIT` 🟢 2026-10-11
- [zj-ai-lab/shuanglv-legal-skills](https://github.com/zj-ai-lab/shuanglv-legal-skills) — 让 AI Agent 按照律师的工作逻辑处理事实、证据、法律、策略与文书。 · 🟢 2026-08-20
- [Themis-Legal-Framework/themis-skills](https://github.com/Themis-Legal-Framework/themis-skills) — Themis 技能：诉讼文书 · `MIT` 🟢 2025-12-28
- [beatricemalatesta99/contract-review-agent](https://github.com/beatricemalatesta99/contract-review-agent) — 合同审查 Agent —— 原型 · `MIT` 🟢 2026-04-27
- [ypatel39-commits/c2-contract-risk](https://github.com/ypatel39-commits/c2-contract-risk) — C2 —— LLM 合同条款风险引擎 · `MIT` 🟢 2026-05-01
- [Vlad1343/ContractLawAI-UK](https://github.com/Vlad1343/ContractLawAI-UK) — 面向英国合同法的离线 AI 法律研究助理 · `None` 🟢 2026-02-14
- [GPTScan/GPTScan](https://github.com/GPTScan/GPTScan) — ICSE'24 GPTScan：结合 GPT 与程序分析检测智能合约逻辑漏洞 · `Jv` `AGPL` 🟡 2024-12-11
- [qingyun1022/smart_contract_reviewer](https://github.com/qingyun1022/smart_contract_reviewer) — 智能合同审查系统是一个基于人工智能的合同分析工具，旨在帮助法律专业人员和企业快速识别合同中的风险条款，提供法律建议，并生成专业的审查报告。 · `Py` 🟡 2025-05-14
- [JKerbin/SCO-Smart-Contract-Obfuscation-Tool](https://github.com/JKerbin/SCO-Smart-Contract-Obfuscation-Tool) — 可视化、高度集成的一体化代码混淆工具，专用于智能合约源码 · `Vue` `Apache` 🟡 2025-03-23
- [deftio/provisional-patent-template](https://github.com/deftio/provisional-patent-template) — 面向发明人的临时专利申请模板 · 🟡 2025-09-15
- [LexPredict/lexpredict-lexnlp](https://github.com/LexPredict/lexpredict-lexnlp) — LexNLP —— 面向法律与监管文本的开源 NLP 库（抽取日期、金额、引证、定义） · `Nb` `AGPL` 🔴 2024-05-27
- [ttttccxxui/legal-prompts-for-gpt](https://github.com/ttttccxxui/legal-prompts-for-gpt) — 一个开源的法律提示词集 · `MIT` 🔴 2023-03-15
- [muellerberndt/smashing-smart-contracts](https://github.com/muellerberndt/smashing-smart-contracts) — 关于基于符号执行的 EVM 智能合约安全分析的文章 · `HTML` 🔴 2019-08-12
- [LouisTsai-Csie/awesome-smart-contract-analysis-tools](https://github.com/LouisTsai-Csie/awesome-smart-contract-analysis-tools) — 智能合约分析工具精选 · 🔴 2024-03-30
- [ConsenSysDiligence/mythx-cli](https://github.com/ConsenSysDiligence/mythx-cli) — MythX 智能合约安全分析 API 的命令行工具 · `Py` `MIT` 🔴 2024-03-20
- [smartbugs/smartbugs-results](https://github.com/smartbugs/smartbugs-results) — 本仓库包含 9 款工具对 47,587 份智能合约的漏洞分析原始结果 · `Apache` 🔴 2020-07-24
- [DependableSystemsLab/SolidiFI](https://github.com/DependableSystemsLab/SolidiFI) — SolidiFI：通过缺陷注入系统性评估智能合约静态分析工具的自动化框架 · `Soli` 🔴 2024-02-03
- [crytic/diffusc](https://github.com/crytic/diffusc) — 简化智能合约升级审阅的实验性工具 · `Soli` `AGPL` 🔴 2024-03-25
- [Gingernaut/Robot-Lawyer](https://github.com/Gingernaut/Robot-Lawyer) — 帮助生成法律文书的友好聊天机器人。获 CourtHack2016 冠军 · `CSS` `MIT` 🔴 2017-10-04
- [gasgauge/gasgauge.github.io](https://github.com/gasgauge/gasgauge.github.io) — Gas Gauge 官网：分析智能合约 Gas 耗尽漏洞的安全工具 · `Soli` `GPL3` 🔴 2021-05-06
- [block42-blockchain-company/smart-wedding-contract](https://github.com/block42-blockchain-company/smart-wedding-contract) — 智能婚礼合同 · `MIT` 🔴 2019-07-23
- [ahmetkumass/contract-analyzer](https://github.com/ahmetkumass/contract-analyzer) — 使用 Meta-Llama-3-8B-Instruct 的合同分析 RAG 系统 · `None` 🔴 2024-10-07

## 检索与引证工具

引证解析、核验、法律检索与 RAG 基础设施。

- [mhfed/vn-law-check](https://github.com/mhfed/vn-law-check) — 面向越南网站和应用的开源合规审计。让 AI coding agent 按越南法核查法律风险并给出修改建议 · 🟢 2026-12-09
- [thomasunise/casecite](https://github.com/thomasunise/casecite) — CaseCite —— 开源、可自托管的法 RAG 判例研究与文档分析平台 · `Py` `Apache` 🟢 2026-11-05
- [lawglance/lawglance](https://github.com/lawglance/lawglance) — 免费开源的、基于 RAG 的 AI 法律助理 · `Nb` `Apache` 🟢 2026-09-21
- [freelawproject/eyecite](https://github.com/freelawproject/eyecite) — 从任意文本块中查找法律引证 · `Py` `BSD-2-Cl` 🟢 2026-12-01
- [sybil-solutions/all-historical-evidence-of-jesus-christ](https://github.com/sybil-solutions/all-historical-evidence-of-jesus-christ) — 耶稣的历史证据档案：研究资料（PDF）、新约、诺斯替与经外福音书、教会文献 · `Py` 🟢 2026-10-27
- [Ali-Marandi/FinLegal-Chat](https://github.com/Ali-Marandi/FinLegal-Chat) — 面向金融法律文档分析的 AI 聊天机器人 · `Py` 🟢 2026-08-26
- [run-llama/legal-kb](https://github.com/run-llama/legal-kb) — 法律文档知识库。Index v2 演示 · `TS` 🟢 2026-11-03
- [hoorangyee/LRAGE](https://github.com/hoorangyee/LRAGE) — 专为法律领域适配的 RAG 管线评测框架 · `Py` `MIT` 🟢 2026-07-03
- [cakho6179/AI_RAG_LEGAL](https://github.com/cakho6179/AI_RAG_LEGAL) — LegalRAG —— 面向越南的 AI 法律助理 · `Py` 🟢 2026-08-10
- [AI4CharityPL/kancelaria-lex](https://github.com/AI4CharityPL/kancelaria-lex) — 完全本地化的波兰法律案卷 AI——设计上杜绝编造引证。免费使用 · `Py` `MIT` 🟢 2026-08-23
- [raindrum/citeurl](https://github.com/raindrum/citeurl) — 从法律引证生成超链接的可扩展工具 · `Py` `MIT` 🟢 2026-09-25
- [miles2005-web/eu-ai-act-legal-rag-prototype](https://github.com/miles2005-web/eu-ai-act-legal-rag-prototype) — 欧盟数字法规评估平台 · `MIT` 🟢 2026-08-02
- [mikeethanh/Vietnamese-Legal-Chatbot-RAG-System](https://github.com/mikeethanh/Vietnamese-Legal-Chatbot-RAG-System) — 越南法律聊天机器人 RAG 系统 · `MIT` 🟢 2026-03-23
- [wahidur028/Legal-Query-RAG](https://github.com/wahidur028/Legal-Query-RAG) — 法律查询 RAG（LQ-RAG） · `None` 🟢 2026-09-01
- [kgoyal15/dapei-legal-rag](https://github.com/kgoyal15/dapei-legal-rag) — DAPEI：面向法律合同检索的定义感知预嵌入注入 · `None` 🟢 2026-05-12
- [Nimistu/nimistu-estonia-case-law-citations](https://github.com/Nimistu/nimistu-estonia-case-law-citations) — 爱沙尼亚判例引证网络 · `CC-BY-SA` 🟢 2026-11-30
- [ShannonLeeYuehErn/SG-LegalCite](https://github.com/ShannonLeeYuehErn/SG-LegalCite) — SG-LegalCite：面向新加坡法引证检索的原理增强基准 · `MIT` 🟢 2026-10-31
- [yabooung/jp-law-citation-graph](https://github.com/yabooung/jp-law-citation-graph) — English · 日本語 · 한국어 · `Apache` 🟢 2026-12-04
- [Somnath1998g/LegalMind-Qwen3-Hybrid-RAG](https://github.com/Somnath1998g/LegalMind-Qwen3-Hybrid-RAG) — 面向 7,973 份印度与英国法院判决的端到端法律 NLP 与生成式 AI 管线 · `None` 🟢 2026-10-17
- [zeroentropy-ai/legalbenchrag](https://github.com/zeroentropy-ai/legalbenchrag) — LegalBench-RAG 论文的配套仓库 · `Py` `MIT` 🟡 2025-05-30
- [Azure-Samples/graphrag-legalcases-postgres](https://github.com/Azure-Samples/graphrag-legalcases-postgres) — 用 Azure 上 PostgreSQL 的生成式 AI 能力构建的法律研究 Copilot 示例方案 · `Nb` `MIT` 🟡 2025-03-06
- [meowwkhoa/End-To-End-Agentic-RAG-Workflow-for-Answering-Vietnamese-Legal-Traffic-questions](https://github.com/meowwkhoa/End-To-End-Agentic-RAG-Workflow-for-Answering-Vietnamese-Legal-Traffic-questions) — 用 Jenkins 在 K8s 上部署 agentic RAG 工作流，回答越南交通法问题 · `Nb` 🟡 2025-04-02
- [gaeldatascience/iattorney-french-legal-rag](https://github.com/gaeldatascience/iattorney-french-legal-rag) — IAttorney —— 法国法律 RAG 助理 · `MIT` 🟡 2025-08-06
- [Park-Hip/Legal-RAG-Chatbot](https://github.com/Park-Hip/Legal-RAG-Chatbot) — 直接从官方法律来源提供可靠法律建议的 RAG 聊天机器人 · `None` 🟡 2025-08-23
- [neo4j-product-examples/graphrag-contract-review](https://github.com/neo4j-product-examples/graphrag-contract-review) — 合同审查 Agent 演示 · `Py` `Apache` 🔴 2024-11-02
- [adelevie/walverine](https://github.com/adelevie/walverine) — 用 Node 抽取判例引证 · `JS` 🔴 2014-05-07

## 文档处理

法律文件的 OCR、解析、脱敏、红线与版本比对。

- [wraft/wraft](https://github.com/wraft/wraft) — Wraft 是一个开源文档全生命周期管理平台 · `Elix` `AGPL` 🟢 2026-10-03
- [moyupeng0422/legal-doc-redactor](https://github.com/moyupeng0422/legal-doc-redactor) — 一款完全离线的法律文档脱敏工具，支持脱敏和还原两大核心功能，数据不上传，安全可控。 · `MIT` 🟢 2026-03-29
- [caipeijia833/doc-redaction](https://github.com/caipeijia833/doc-redaction) — 本地优先的离线文档脱敏与还原：办公文档、法律案卷、图片、音视频 · `Jv` `Apache` 🟢 2026-10-03
- [jamietso/Tabular_Review](https://github.com/jamietso/Tabular_Review) — 面向法律从业者的 AI 表格化审阅工具 · `TS` `MIT` 🟢 2026-01-27
- [OssamaLouati/Legal-AI_Project](https://github.com/OssamaLouati/Legal-AI_Project) — 自动化法律文书分析平台，把繁琐的分析流程自动化 · `TS` 🟢 2026-03-15
- [gandhiashutosh14/contract-clause-extraction](https://github.com/gandhiashutosh14/contract-clause-extraction) — 合同条款抽取：审计与检查权 · `MIT` 🟢 2026-09-17
- [AnjaneyaTripathi/knowledge_graph](https://github.com/AnjaneyaTripathi/knowledge_graph) — 基于 SEC 网站诉讼公告文本的法律文档知识图谱 · `Nb` 🔴 2022-02-15

## 其他 Awesome 列表

其他法律开源索引——也值得看。

- [ankane/awesome-legal](https://github.com/ankane/awesome-legal) — 面向公司的免费法律文书模板合集（是文档不是 AI 代码，仅供参考） · `CC0-1.0` 🟢 2026-07-04
- [lawve-ai/awesome-legal-skills](https://github.com/lawve-ai/awesome-legal-skills) — 精选的 Agent 技能清单，用于自动化法律工作 · `Py` 🟢 2026-10-19
- [w95/awesome-claude-corporate-skills](https://github.com/w95/awesome-claude-corporate-skills) — 166 个可直接使用的 Claude AI 技能，按企业职能组织——高管、财务、HR、市场、销售等 · `Py` `MIT` 🟢 2026-02-26
- [openlegaldata/awesome-legal-data](https://github.com/openlegaldata/awesome-legal-data) — 法律文本处理的数据集与资源合集 · 🟢 2026-12-01
- [Vaquill-AI/awesome-legaltech](https://github.com/Vaquill-AI/awesome-legaltech) — 精选 LegalTech 资源清单——开源平台、AI 模型、MCP 服务器、公司、数据集等 · 🟢 2026-10-26
- [lilialla/awesome-legal-ai-zh](https://github.com/lilialla/awesome-legal-ai-zh) — 📚 给中国律师/法务的一站式开源 AI 工具地图｜200+ 个 gh 核验开源仓·按工作场景分类·能否商用标注｜awesome list · `Py` 🟢 2026-10-28
- [tanko-r/awesome-legal-tech](https://github.com/tanko-r/awesome-legal-tech) — 面向律师与法律科技开发者的实用软件、仓库与应用合集 · `HTML` 🟢 2026-12-07
- [chen-friedman/awesome-legaltech](https://github.com/chen-friedman/awesome-legaltech) — 精选开源法律 AI 与 LegalTech——工具、数据集、基准与学习资源。全球范围，按法域标注 · `CC0-1.0` 🟢 2026-04-06
- [apiotrowski-afk/awesome-legaltech-pl](https://github.com/apiotrowski-afk/awesome-legaltech-pl) — 法律即代码——波兰法律工具、数据与模型目录 · `Py` `CC-BY-4.` 🟢 2026-11-27
- [ishandutta2007/Awesome-Legal](https://github.com/ishandutta2007/Awesome-Legal) — 面向法律工作流的 AI agent 相关 SaaS 产品与开源项目精选 · `MIT` 🟢 2026-11-07
- [hecongqing/Awesome-LLM4Law](https://github.com/hecongqing/Awesome-LLM4Law) — 法律任务大语言模型综述：进展、前景与挑战（Computer Science Review） · 🟢 2026-01-14
- [kingselyjoe/awesome-legal-dsh](https://github.com/kingselyjoe/awesome-legal-dsh) — ⚖️ 法律版 DeepSeek Harness 工具集合——DSH 原生法律项目/Skill/广义法律 AI 全景清单，按 star 排列。Awesome list for legal x DeepSeek Har… · `MIT` 🟢 2026-08-17
- [matematicsolutions/awesome-matematic-skills-pl](https://github.com/matematicsolutions/awesome-matematic-skills-pl) — 波兰法律 AI 技能中心——8 个 Claude Code / Cowork 包中的 45 个技能（LLM 输出核验、波兰/欧盟判例、DOCX） · `Py` `MIT` 🟢 2026-11-20
- [rnckp/awesome-open-legal-switzerland](https://github.com/rnckp/awesome-open-legal-switzerland) — 瑞士开放法律数据源、工具与资源精选 · `Py` `CC0-1.0` 🟢 2026-11-28
- [simonpierreboucher02/awesome-llm-law](https://github.com/simonpierreboucher02/awesome-llm-law) — 大语言模型与法律领域交叉的资源精选——模型、数据等 · 🟢 2026-02-24
- [inhouseapac/awesome-in-house-legal](https://github.com/inhouseapac/awesome-in-house-legal) — 为公司法务团队做实际工作的开源项目精选，由 IN-HOUSE APAC 维护 · `CC0-1.0` 🟢 2026-06-11
- [gbrussich52/awesome-legal-mcp-servers](https://github.com/gbrussich52/awesome-legal-mcp-servers) — 面向律所的 AI 工具与 MCP 服务器精选——法律研究、合同审查、案件管理、计费、合规 · 🟢 2026-11-23
- [HumblePaper/awesome-legal-ai-benchmarks](https://github.com/HumblePaper/awesome-legal-ai-benchmarks) — 法律 AI 基准精选 · `CC0-1.0` 🟢 2026-11-06
- [maastrichtlawtech/awesome-legal-nlp](https://github.com/maastrichtlawtech/awesome-legal-nlp) — 来自全网的法律 NLP（LegalNLP）资源精选 · `MIT` 🟡 2025-10-14
- [pengxiao-song/awesome-chinese-legal-resources](https://github.com/pengxiao-song/awesome-chinese-legal-resources) — 📝 An Awesome Collection of Chinese Legal Dataset and Relevant Resources. 致力于收集全面的中文法律数据源 · 🔴 2023-06-20
- [dalinvip/Awesome-Law-NLP-Research-Work](https://github.com/dalinvip/Awesome-Law-NLP-Research-Work) — 法律 NLP 研究、论文、竞赛与在线系统精选 · `Apache` 🔴 2023-03-20
- [CSHaitao/Awesome-LegalAI-Resources](https://github.com/CSHaitao/Awesome-LegalAI-Resources) — 本仓库旨在汇集全部 LegalAI 数据，推动智能司法系统开发 · `MIT` 🔴 2023-07-15
- [officeanddragons/awesome-lawtech](https://github.com/officeanddragons/awesome-lawtech) — 社区精选的法律科技软件与学习资源清单 · `HTML` 🔴 2019-10-03
- [Liquid-Legal-Institute/Meta-Lex](https://github.com/Liquid-Legal-Institute/Meta-Lex) — 面向所有对法律职业与行业变革感兴趣者的精选清单 · `CC-BY-SA` 🔴 2022-06-27
- [monk1337/awesome-legal-machine-learning](https://github.com/monk1337/awesome-legal-machine-learning) — 按语言整理的法律机器学习算法、学习资料、库与软件精选 · 🔴 2021-11-22

---

## 贡献

发现遗漏、停更或标错的法律 AI 仓库？见 [CONTRIBUTING.md](CONTRIBUTING.md)。
每条都必须是**代码仓库**——数据门户、API 文档和产品官网不在收录范围。

## 许可

[![CC0](https://licensebuttons.net/p/zero/1.0/80x15.png)](https://creativecommons.org/publicdomain/zero/1.0/)

列表本身 CC0，各链接项目保留各自许可证。
