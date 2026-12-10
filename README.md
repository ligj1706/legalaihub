# Legal AI Hub

**English** · [中文版](README.zh.md) · [Contributing](CONTRIBUTING.md)

![Updated](https://img.shields.io/badge/updated-2026--12-brightgreen)

> **A survey of the open-source legal AI landscape — what exists, what it does, and where the ecosystem is going.**

Open-source projects related to legal work — from the infrastructure layer to end-user products:

- **Full-stack Legal Platforms** — Self-hostable or open-source platforms you can run as a whole product.
- **Legal Agent Frameworks & Orchestration** — Agent frameworks, multi-agent orchestration, and harnesses built for legal work.
- **General Agent Harnesses (legal-ready)** — General-purpose agent harnesses that legal projects are actually built on.
- **Open-weight Legal Models** — Legal-domain and legal-adapted language models you can download and run.
- **Data & Corpora (code only)** — Repositories that ship the code to build a legal dataset — statute scrapers, court scrapers, corpus builders.
- **Benchmarks & Evaluation** — Evaluation suites, benchmarks, and rubrics for legal AI.
- **MCP Servers** — Model Context Protocol servers exposing legal data and tools to any MCP-capable agent.
- **Agent Skills & Prompt Packs** — Reusable SKILL.md / prompt packages encoding legal procedures.
- **Retrieval & Citation Tooling** — Citation parsing, verification, legal search, and RAG infrastructure.
- **Document Processing** — OCR, parsing, redaction, redlining, and document diffing for legal files.
- **Other Awesome Lists** — Other legal open-source indexes — read these too.

**How to read it:**

- Entries are grouped by what the project *is*.
- Each entry carries a mark and a date: 🟢 updated within 12 months · 🟡 12–24 months · 🔴 24+ months or archived.
  Dates are informational — check the project yourself before relying on it.
- A few model entries link to Hugging Face, where the model actually lives, rather than to a GitHub repo.

**What the list shows:** the oldest legal-domain base models (ChatLaw, DISC-LawLLM, lawyer-llama)
are a quiet historical layer, while recent activity has moved to MCP servers, agent skills, and
small national open-weight models — XLaw-JP passing the Japanese bar exam, OpenThai citing Thai
statute sections, Apertus from the Swiss AI Initiative.

---

## Contents

- [Full-stack Legal Platforms](#full-stack-legal-platforms)
- [Legal Agent Frameworks & Orchestration](#legal-agent-frameworks--orchestration)
- [General Agent Harnesses (legal-ready)](#general-agent-harnesses-legal-ready)
- [Open-weight Legal Models](#open-weight-legal-models)
- [Data & Corpora (code only)](#data--corpora-code-only)
- [Benchmarks & Evaluation](#benchmarks--evaluation)
- [MCP Servers](#mcp-servers)
- [Agent Skills & Prompt Packs](#agent-skills--prompt-packs)
- [Retrieval & Citation Tooling](#retrieval--citation-tooling)
- [Document Processing](#document-processing)
- [Other Awesome Lists](#other-awesome-lists)
---

## Full-stack Legal Platforms

Self-hostable or open-source platforms you can run as a whole product.

- [firelex/suzielaw](https://github.com/firelex/suzielaw) — An open-source alternative to Harvey. A legal-AI workspace where lawyers chat with a specialized assistant ("Counsel"), upload contracts and filin · `TS` `MIT` 🟢 2026-10-07
- [open-legal-products/mike](https://github.com/open-legal-products/mike) — Open Source Legal AI Platform · `TS` `MIT` 🟢 2026-12-09
- [FuturixAI-and-Quantum-Works/Prism-Legal-OS](https://github.com/FuturixAI-and-Quantum-Works/Prism-Legal-OS) — Open-source legal AI for contract analysis, legal research, and litigation · `TS` `AGPL` 🟢 2026-10-03
- [openlegaldata/oldp](https://github.com/openlegaldata/oldp) — Open Legal Data Platform · `Py` `MIT` 🟢 2026-12-04
- [discover-legal/BigLaw](https://github.com/discover-legal/BigLaw) — AI for legal work. · `Go` `Apache` 🟢 2026-12-03
- [jlawyerorg/j-lawyer-org](https://github.com/jlawyerorg/j-lawyer-org) — j-lawyer.org core project and builds. · `AGPL` 🟢 2026-12-07
- [antrc2/R2AI2026-BUILD-AI-LEGAL-ASSISTANT](https://github.com/antrc2/R2AI2026-BUILD-AI-LEGAL-ASSISTANT) — ⚖️ Legal RAG Chatbot — Vietnamese Legal Q&A API · `Py` 🟢 2026-07-24
- [SuffolkLITLab/docassemble-AssemblyLine](https://github.com/SuffolkLITLab/docassemble-AssemblyLine) — Quickly go from a paper court form to a runnable, guided, step-by-step web application powered by Docassemble. · `Py` `MIT` 🟢 2026-12-08
- [leo123-tto/case-board](https://github.com/leo123-tto/case-board) — CaseBoard: free lawyer case-management software and a local-first legal AI workbench for macOS and Windows (0.4.x source open; 0.5 available as a f… · `Rs` 🟢 2026-12-07
- [HeShen-1/AI-Powered-LegalComplianceAssistant](https://github.com/HeShen-1/AI-Powered-LegalComplianceAssistant) — AI legal service platform combining automated review, Q&A and report generation, aimed at helping SMEs and law firms review contracts faster and re… · `Jv` `Apache` 🟢 2026-03-09
- [Lawyer-ray/FachuanHybridSystem](https://github.com/Lawyer-ray/FachuanHybridSystem) — Source-available legal system for private deployment with self-hosted data — not a demo, but a stack running 24/7 in production. · 🟢 2026-12-09
- [Samix2026/saudi-legal-ai-framework](https://github.com/Samix2026/saudi-legal-ai-framework) — Preliminary legal research only — not legal advice. · `MIT` 🟢 2026-12-02
- [Youchu-lawhub/cn-litigation-toolkit](https://github.com/Youchu-lawhub/cn-litigation-toolkit) — End-to-end litigation toolkit for practising lawyers and in-house counsel in China. · 🟢 2026-07-11
- [lawflow-boop/LawLink](https://github.com/lawflow-boop/LawLink) — Open-source, self-hosted case management for solo lawyers and small firms: matter workbench, admin console, approvals, court correspondence, financ… · `TS` `MIT` 🟢 2026-11-02
- [sanketjadhav09/ClearClause-Legal-AI-Assistant](https://github.com/sanketjadhav09/ClearClause-Legal-AI-Assistant) — ⚖️ ClearClause — A Legal AI Assistant · `MIT` 🟢 2026-06-06
- [varunreddy03-builds/vidhi-legal-platform](https://github.com/varunreddy03-builds/vidhi-legal-platform) — AI assists. Sources support. Graphs connect. Logic verifies. Lawyers decide. · 🟢 2026-11-19
- [Vaquill-AI/google-docs-addon](https://github.com/Vaquill-AI/google-docs-addon) — Legal AI contract copilot for Google Docs. Svelte 5 + Apps Script thin client with native tracked-change redlines, review, drafting, and grounded c… · `Sv` `Apache` 🟢 2026-09-06
- [stepuplaw/elder-fraud-toolkit](https://github.com/stepuplaw/elder-fraud-toolkit) — Credit-freeze letter generator (self-service or POA/guardian route) for all three bureaus, plus one-tap fraud-prevention hotlines, vCard and QR codes. · `TS` `MIT` 🟢 2026-09-28
- [llSourcell/InstantLegalDotAI](https://github.com/llSourcell/InstantLegalDotAI) — Full-stack web app that generates legal documents with AI · `HTML` `MIT` 🟡 2025-08-19
- [derekgan08/CaseAce-law-firm-management-system-backend](https://github.com/derekgan08/CaseAce-law-firm-management-system-backend) — Web Engineering and Technologies Project: CaseAce Backend · 🟡 2024-12-21
- [foxminchan/LawKnowledge](https://github.com/foxminchan/LawKnowledge) — A legal knowledge search and Q&A application based on Vietnam's Legal Code and legal document database ⚖️ · `TS` `MIT` 🔴 2024-03-17
- [openlawteam/openlaw-core](https://github.com/openlawteam/openlaw-core) — Shared Scala libraries for the OpenLaw project · `Apache` 🔴 2021-08-03
- [firica/legalai](https://github.com/firica/legalai) — An AI assistant for EU regulations regarding AI · `Py` 🔴 2024-07-07
- [judsonmitchell/ClinicCases](https://github.com/judsonmitchell/ClinicCases) — ClinicCases is a web-based case management system designed specifically for law school clinics · `HTML` 🔴 2023-09-30

## Legal Agent Frameworks & Orchestration

Agent frameworks, multi-agent orchestration, and harnesses built for legal work.

- [AnttiHero/lavern](https://github.com/AnttiHero/lavern) — An agentic law firm. Yours. 67 specialist AI agents that review documents through evidence-backed debate, with mandatory human gates and a 10-pass ver · `TS` `Apache-2.0` 🟢 2026-09-05
- [eigenweltlabs/legalwork](https://github.com/eigenweltlabs/legalwork) — LegalWork, a local computer-use agent for law firms, by Eigenwelt Labs. Review, redline, and draft documents on your own machine with the model you… · `TS` `MIT` 🟢 2026-12-09
- [vikashjeyaraman/opencouncil-contract-inspector](https://github.com/vikashjeyaraman/opencouncil-contract-inspector) — Proven 2026 Multi-Agent AI Review System – Verdict-Driven Quality Control · 🟢 2026-12-10
- [meta-models/legal-agent-workshop](https://github.com/meta-models/legal-agent-workshop) — Code for building an AI legal agent using Muse Code and Muse Spark · `Py` `MIT` 🟢 2026-11-06
- [XMUDeepLIT/LegalGraphRAG](https://github.com/XMUDeepLIT/LegalGraphRAG) — [ACL'26 Main] Official code for "LegalGraphRAG: Multi-Agent Graph Retrieval-Augmented Generation for Reliable Legal Reasoning". · `Py` 🟢 2026-10-31
- [WenzhuoXu/lawgent](https://github.com/WenzhuoXu/lawgent) — Lawgent — an open-source legal AI agent. 40 official legal databases in 23 jurisdictions, citation-verified; runs on its own loop or inside Claude Cod · `Py` `MIT` 🟢 2026-11-29

## General Agent Harnesses (legal-ready)

General-purpose agent harnesses that legal projects are actually built on.

- [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) — DeepSeek Harness: Everything is a Plugin. · `TS` `MIT` 🟢 2026-12-05
- [anomalyco/opencode](https://github.com/anomalyco/opencode) — Open-source coding agent for the terminal — a Claude Code alternative. · `TS` `MIT` 🟢 2026-12-10
- [earendil-works/pi](https://github.com/earendil-works/pi) — Minimal, extensible terminal coding agent harness — agent loop, TUI, and coding CLI; a Claude Code alternative. · `TS` `MIT` 🟢 2026-12-10
- [HKUDS/nanobot](https://github.com/HKUDS/nanobot) — Your lightweight open-source personal agent. · `Py` `MIT` 🟢 2026-12-10
- [codewhale-hq/Codewhale](https://github.com/codewhale-hq/Codewhale) — Open-source Rust coding agent for terminal, web, and desktop. Any model, multi-agent fleets, MCP & plugins, OS sandboxing, and session receipts. · `Rs` `MIT` 🟢 2026-12-10
- [esengine/DeepSeek-Reasonix](https://github.com/esengine/DeepSeek-Reasonix) — A reliable coding agent for complex software engineering tasks. · `Go` `MIT` 🟢 2026-11-12
- [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI) — Make Any Website your CLI & automate your logged-in Chrome for AI agents (Claude Code, Cursor, MCP). 170+ built-in site adapters + general browser pri · `JS` `Apache-2.0` 🟢 2026-12-09
- [omnigent-ai/omnigent](https://github.com/omnigent-ai/omnigent) — Omnigent is an open-source AI agent framework and meta-harness: orchestrate Claude Code, Codex, Cursor, Pi, and custom agents — swap harnesses without · `Py` `Apache-2.0` 🟢 2026-12-10
- [aden-hive/hive](https://github.com/aden-hive/hive) — Multi-Agent Harness for Production AI · `Py` `Apache-2.0` 🟢 2026-12-10
- [iAmCorey/Wake](https://github.com/iAmCorey/Wake) — All your AI agent sessions in one place — browse, search, resume. Rust + GPUI. · `Rs` `MIT` 🟢 2026-11-25
- [agentplugins/agent-plugins-spec](https://github.com/agentplugins/agent-plugins-spec) — Agent Plugins — An open standard for packaging agent extensions as distributable plugins · 🟢 2026-12-10
- [hieuphung97/dely](https://github.com/hieuphung97/dely) — Multi-harness control protocol that turns requests into approved design contracts, orchestrating isolated worker sessions for sequential implementa… · `JS` `MIT` 🟢 2026-11-20

## Open-weight Legal Models

Legal-domain and legal-adapted language models you can download and run.

- [Ramseygithub/ai-legal-compliance-assistant](https://github.com/Ramseygithub/ai-legal-compliance-assistant) — AI-powered legal compliance assistant for alcohol beverage pricing laws — extracts, analyzes, and explains New York state-level regulationsusing RA… · `Py` 🟢 2026-02-03
- [Jeryi-Sun/LLM-and-Law](https://github.com/Jeryi-Sun/LLM-and-Law) — This repository is dedicated to summarizing papers related to large language models with the field of law · 🟢 2026-12-08
- [el1ght/aulite](https://github.com/el1ght/aulite) — EU AI Act compliance proxy for AI systems. · `TS` 🟢 2026-06-14
- [QiYao-Wang/AutoPatent](https://github.com/QiYao-Wang/AutoPatent) — [JCIP 2026] Repository of AutoPatent. · `JS` 🟢 2026-01-04
- [Paparusi/legal-ai-agent](https://github.com/Paparusi/legal-ai-agent) — 🇻🇳 Tiếng Việt \| 🇺🇸 English · `Py` `MIT` 🟢 2026-03-21
- [zoharbabin/due-diligence-agents](https://github.com/zoharbabin/due-diligence-agents) — Legal flags a risk. Finance flags another. · `Py` `Apache` 🟢 2026-12-04
- [adityaprasad-sudo/ExploreSingapore](https://github.com/adityaprasad-sudo/ExploreSingapore) — A sophisticated RAG intelligence engine for Singaporean laws, policies, and history. · `Py` `MIT` 🟢 2026-04-21
- [sure-scale/doc-haus](https://github.com/sure-scale/doc-haus) — The open-source legal AI agent. Documents stay on your disk and redlines arrive in Word as tracked changes. Fork of OpenCode. · `TS` `GPL3` 🟢 2026-11-28
- [Ranjith00005/LawLens](https://github.com/Ranjith00005/LawLens) — AI-powered legal research assistant providing legal advisory, case outcome prediction, and report generation from PDF documents using FastAPI, Stre… · `Py` `MIT` 🟢 2026-09-07
- [Hazrat-Ali9/LLM-based-Bangla-Legal-Document-Understanding](https://github.com/Hazrat-Ali9/LLM-based-Bangla-Legal-Document-Understanding) — Bengali legal document understanding with LLMs. · 🟢 2026-08-15
- [CSHaitao/LegalAgentBench](https://github.com/CSHaitao/LegalAgentBench) — The official repo for our paper: LegalAgentBench: Evaluating LLM Agents in Legal Domainl · `Py` 🟢 2026-04-10
- [aieng-abdullah/production-rag-assistant](https://github.com/aieng-abdullah/production-rag-assistant) — RAG for legal and academic documents with quote-level verification: each claim cites a source chunk, the quoted text is checked word for word, and… · `Py` `MIT` 🟢 2026-10-24
- [janderswag/docuchat.app](https://github.com/janderswag/docuchat.app) — Private, self-hosted document chat for attorneys: parse legal PDFs and query them with local open-source LLMs (Ollama) + verifiable page citations. · `Py` `MIT` 🟢 2026-07-22
- [jaablon/buried-events-parser](https://github.com/jaablon/buried-events-parser) — Find buried material events in SEC 8-K filings the filer did not report. Pure Python regex classifier, no LLM. Powered by FilingFirehose. · `Py` `MIT` 🟢 2026-06-19
- [nmhieuhieuhieu/LegalChatbotVN_UETThesis](https://github.com/nmhieuhieuhieu/LegalChatbotVN_UETThesis) — AI-Powered Legal Advisory System for Vietnamese Law · `MIT` 🟢 2026-05-14
- [iapp/openthai2.0-legal-thaillm-nemotron-3-nano-30b-a3b](https://huggingface.co/iapp/openthai2.0-legal-thaillm-nemotron-3-nano-30b-a3b) — OpenThai 2.0 Legal — 30B MoE (~3B active) on Nemotron-3, trained with NeMo (CPT/SFT/GRPO). Recalls Thai statutes and cites law name + section as JS… · `NVIDIA Open Model` 🟢 2026-07
- [ivo/sage](https://aidb.intlo.com/blog/2026-10-03-ivo-releases-ivo-sage-first-open-source-legal-ai-model-post-trained-f) — Ivo Sage — DeepSeek V4 Flash base, post-trained; LAB all-pass 7.2%→15.6%. · `Open` 🟢 2026-10
- [litil/litil-one](https://litil.ai/litil-one) — LiTiL One — 27B (16.5GB) post-trained on Qwen3.8-27B; runs on a single workstation GPU; LAB Contracts 13.3%, beats Kimi K3 and Opus 5.5. · `Open` 🟢 2026-09
- [navinsreyas/LLM-Finetune-LegalRisk](https://github.com/navinsreyas/LLM-Finetune-LegalRisk) — title: Legalrisk Analyzer · `MIT` 🟢 2026-07-24
- [swiss-ai/Apertus-v1.5-70B](https://huggingface.co/swiss-ai/Apertus-v1.5-70B) — Apertus 1.5 70B — Swiss AI Initiative, fully open (weights + data + recipes), 17T tokens, 262k context, multimodal. Apache-2.0; used by Swiss publi… · `Apache` 🟢 2026-09
- [X-LawJapan/xlaw-jp-27b](https://huggingface.co/X-LawJapan/xlaw-jp-27b) — XLaw-JP-27B — Qwen3.8-27B base, hybrid retrieval over all JP statutes + 31k case summaries, self-distilled QLoRA, contract LoRA adapter, 4-sample v… · `Apache` 🟢 2026-10
- [PKU-YuanGroup/ChatLaw](https://github.com/PKU-YuanGroup/ChatLaw) — ChatLaw: a powerful LLM tailored for Chinese legal work, trained to answer law questions grounded in Chinese statutes. · `AGPL` 🟡 2025-01-04
- [FudanDISC/DISC-LawLLM](https://github.com/FudanDISC/DISC-LawLLM) — DISC-LawLLM: an intelligent legal system powered by large language models, offering a wide range of legal services for Chinese law. · `Py` `Apache` 🟡 2025-05-27
- [irlab-sdu/fuzi.mingcha](https://github.com/irlab-sdu/fuzi.mingcha) — Fuzi Mingcha judicial LLM, built by Shandong University, Inspur Cloud and China University of Political Science and Law on a ChatGLM base with larg… · `Py` `Apache` 🟡 2025-07-30
- [tomasonjo-labs/legal-tech-chat](https://github.com/tomasonjo-labs/legal-tech-chat) — Extract structured data from CUAD contracts using LangChain, build a knowledge graph, and query insights through a LangGraph agent - transforming l… · `Nb` `MIT` 🟡 2025-06-03
- [Azure-Samples/ally-legal-assistant](https://github.com/Azure-Samples/ally-legal-assistant) — Ally – AI Contract Assistant is a Word plugin using Azure OpenAI for contract analysis, real-time Q&A, and auto-markup. · `JS` 🟡 2025-04-29
- [R-A-J-1-3/Law-Advisor](https://github.com/R-A-J-1-3/Law-Advisor) — The fine-tuned Law Advisor with LLaMA 3.2 (3B) is a specialized AI model designed to assist with legal queries and provide insights based on legal… · `Py` `MIT` 🟡 2025-09-27
- [KarlaDSJ/LegalArgumentsLLM](https://github.com/KarlaDSJ/LegalArgumentsLLM) — Discovering the Potential of LLMs in Annotating Legal Texts for Argument Mining · `None` 🟡 2025-11-04
- [shimizumarcel/zero-shot-and-semi-supervised-models-for-legal-judgement-classification](https://github.com/shimizumarcel/zero-shot-and-semi-supervised-models-for-legal-judgement-classification) — zero-shot-and-semi-supervised-models-for-legal-judgement-classification · `None` 🟡 2025-04-30
- [AndrewZhe/lawyer-llama](https://github.com/AndrewZhe/lawyer-llama) — Chinese legal LLaMA — a LLaMA model adapted to the Chinese legal domain. · `Py` `Apache` 🔴 2024-08-28
- [ICLRandD/Blackstone](https://github.com/ICLRandD/Blackstone) — :black_circle: A spaCy pipeline and model for NLP on unstructured legal text. · `Py` `Apache` 🔴 2024-07-16
- [Law-AI/summarization](https://github.com/Law-AI/summarization) — Implementation of different summarization algorithms applied to legal case judgements. · `Py` 🔴 2022-11-09
- [microsoft/mattercenter](https://github.com/microsoft/mattercenter) — Microsoft’s Corporate, External, and Legal Affairs (CELA) group, in partnership with the Office extensibility team, developed Matter Center for Off… · `C#` 🔴 2023-07-07
- [Breakend/PileOfLaw](https://github.com/Breakend/PileOfLaw) — A dataset for pretraining language models targeted for legal tasks. · `Nb` 🔴 2022-06-30
- [Liquid-Legal-Institute/Legal-LLMs-GPTs](https://github.com/Liquid-Legal-Institute/Legal-LLMs-GPTs) — Large Language Models (LLMs) and Generative Pre-trained Transformers (GPTs) for Legal · `CC-BY-SA` 🔴 2023-04-13
- [NisaarAgharia/Indian-LawyerGPT](https://github.com/NisaarAgharia/Indian-LawyerGPT) — Fine-Tuning Falcon-7B, LLAMA 2 with QLoRA to create an advanced AI model with a profound understanding of the Indian legal context. · `Nb` 🔴 2024-02-04
- [thunlp/TopJudge](https://github.com/thunlp/TopJudge) — This is source code of TopJudge which is used to solve the Legal Judgment Prediction(LJP). The details of this model can be found from http://thunlp.o · `MIT` 🔴 2018-08-28
- [CTU-LinguTechies/VN-Law-Advisor](https://github.com/CTU-LinguTechies/VN-Law-Advisor) — Ứng dụng hỗ trợ tra cứu, hỏi đáp tri thức pháp luật dựa trên Bộ pháp điển và CSDL văn bản QPPL Việt Nam. · `TS` `GPL3` 🔴 2024-01-11
- [billvsme/train_law_llm](https://github.com/billvsme/train_law_llm) — Zero-cost LLM fine-tuning starter: step-by-step Colab notebooks to train a legal LLM on microsoft/phi-1_5 and chatglm3, covering LoRA and full-para… · `Nb` 🔴 2023-12-27
- [medelman17/blackstone-api](https://github.com/medelman17/blackstone-api) — Blackstone is a spaCy model and library for processing long-form, unstructured legal text. Here, we wrap Blackstone with a performant API layer wri… · `Py` 🔴 2021-01-12
- [suryanshgupta9933/Law-GPT](https://github.com/suryanshgupta9933/Law-GPT) — Chatbot for Indian Law using Llama-7B-chat using Langchain integration and Streamlit UI. · `Py` `MIT` 🔴 2023-09-24
- [NJU-LegalAI/Legal-ChatGLM](https://github.com/NJU-LegalAI/Legal-ChatGLM) — Legal-ChatGLM: a ChatGLM model fine-tuned on Chinese legal knowledge. · `None` 🔴 2023-04-28
- [InternLM/InternLM-Law](https://github.com/InternLM/InternLM-Law) — [COLING 2025] InternLM-Law: An Open Source Chinese Legal Large Language Model · `Apache` 🔴 2024-05-14
- [Equall/SaulLM-141B-Instruct](https://huggingface.co/Equall/SaulLM-141B-Instruct) — SaulLM 141B — legal LLM continued-pretrained on 540B+ legal tokens (French/US). Largest open legal base model family; last updated 2024-07. · `MIT` 🔴 2024-07

## Data & Corpora (code only)

Repositories that ship the code to build a legal dataset — statute scrapers, court scrapers, corpus builders.

- [hiddendevj/Crawler_Illegal_Cases_In_China](https://github.com/hiddendevj/Crawler_Illegal_Cases_In_China) — Collection of cases where mainland Chinese web-crawler developers were sued or found non-compliant, with the news, filings and statutes behind each… · `HTML` 🟢 2026-03-12
- [lexifina/global-law](https://github.com/lexifina/global-law) — The world's law in one git history. Every word traced to the law that wrote it for any country and any date. · 🟢 2026-12-07
- [freelawproject/courtlistener](https://github.com/freelawproject/courtlistener) — A fully-searchable and accessible archive of court data including growing repositories of opinions, oral arguments, judges, judicial financial reco… · `Py` 🟢 2026-12-09
- [DevnorsAI/devnors-data-python](https://github.com/DevnorsAI/devnors-data-python) — Devnors Data Python SDK: interface and data API over court judgments, statutes, law articles, company registry, annual reports, tax invoices, disho… · `Py` `MIT` 🟢 2026-09-15
- [Liquid-Legal-Institute/Legal-Text-Analytics](https://github.com/Liquid-Legal-Institute/Legal-Text-Analytics) — A list of selected resources, methods, and tools dedicated to Legal Text Analytics. · `CC-BY-SA` 🟢 2026-12-07
- [freelawproject/juriscraper](https://github.com/freelawproject/juriscraper) — An API to scrape American court websites for metadata. · `HTML` `BSD-2-Cl` 🟢 2026-12-08
- [worldwidelaw/legal-sources](https://github.com/worldwidelaw/legal-sources) — Open-source collection scripts for open legal data from 110+ countries maintained by the Legal Data Hunter agent. · `Py` `AGPL` 🟢 2026-12-09
- [ahmeabd/italia-corpus](https://github.com/ahmeabd/italia-corpus) — A continuously updated, machine-readable corpus of Italian legislation. · `MIT` 🟢 2026-07-18
- [neelguha/legal-ml-datasets](https://github.com/neelguha/legal-ml-datasets) — A collection of datasets and tasks for legal machine learning · 🟢 2026-04-19
- [DCCouncil/law-xml](https://github.com/DCCouncil/law-xml) — DC Law - statutes and code - in xml format. (project: https://github.com/DCCouncil/dc-law) · 🟢 2026-12-03
- [RinkeHoekstra/lkif-core](https://github.com/RinkeHoekstra/lkif-core) — The LKIF Core Ontology of Basic Legal Concepts · 🟢 2026-02-23
- [Vaquill-AI/open-india-law](https://github.com/Vaquill-AI/open-india-law) — Open, structured Indian primary law: 32.5M judgment chunks from the Supreme Court and all 25 High Courts, 1. · `TS` `Apache` 🟢 2026-11-17
- [legalize-kr/precedent-kr](https://github.com/legalize-kr/precedent-kr) — Korean court precedents managed as a Git repository: each precedent is a Markdown file, and its ruling date is recorded as the Git commit date. · `None` 🟢 2026-12-09
- [vanga/indian-high-court-judgments](https://github.com/vanga/indian-high-court-judgments) — Code for scraping Indian high court judgments \| Dataset is opensourced via AWS open data exchnage · `Py` 🟢 2026-11-23
- [39la/gitlaw-jp](https://github.com/39la/gitlaw-jp) — Japanese legislation as a Git repo. · `Py` 🟢 2026-11-13
- [OpenNyAI/Opennyai](https://github.com/OpenNyAI/Opennyai) — Opennyai : An efficient NLP Pipeline for Indian Legal documents · `Py` `MIT` 🟢 2026-04-01
- [vanga/indian-supreme-court-judgments](https://github.com/vanga/indian-supreme-court-judgments) — Code for scraping Indian Supreme court judgments \| Dataset is opensourced via AWS open data ecchnage · `Py` `CC-BY-4.` 🟢 2026-10-14
- [Vaquill-AI/open-us-law](https://github.com/Vaquill-AI/open-us-law) — Open, structured corpus of US primary law: 5M+ entries across statutes, regulations, constitutions, court rules and more, plus the ingestion pipeli… · `Py` `Apache` 🟢 2026-11-24
- [cc-archive/legaldb](https://github.com/cc-archive/legaldb) — CC Legal Database: curated repository of Case Law and Scholarship data from around the world in a Django based website. · `Py` `MIT` 🟢 2026-02-26
- [cool-japan/legalis](https://github.com/cool-japan/legalis) — Legalis-RS is a Rust framework for parsing, analyzing, and simulating legal statutes. · `Rs` `Apache` 🟢 2026-12-08
- [lttxzmj/chinese-law-corpus](https://github.com/lttxzmj/chinese-law-corpus) — Structured corpus of Chinese laws, regulations, judicial interpretations and court cases in clean JSON. · 🟢 2026-11-17
- [freelawproject/courtlistener-api-client](https://github.com/freelawproject/courtlistener-api-client) — CourtListener API Client · `BSD-2-Cl` 🟢 2026-12-07
- [maastrichtlawtech/case-law-explorer](https://github.com/maastrichtlawtech/case-law-explorer) — This directory contains the Continuous Integration and Continuous Deployment (CI/CD) configuration for the Case Law Explorer project. · `MIT` 🟢 2026-11-27
- [s4nniyusuf/nigerian-legal-corpus](https://github.com/s4nniyusuf/nigerian-legal-corpus) — A curated corpus of Nigerian legal texts, including the 1999 Constitution, selected Acts and Lagos tenancy law cleaned and structured for information · 🟢 2026-10-16
- [clarvia-org/clarvia-graph](https://github.com/clarvia-org/clarvia-graph) — Open consequence graph, global 1,000-page guidance library (196 countries, 14 languages), Ask Clarvia, and legislation corpus. SDG-10 · SDG-16 · `TS` `EUPL-1.2` 🟢 2026-12-10
- [pythonclcoding/Free-Books](https://github.com/pythonclcoding/Free-Books) — A curated collection of legally free books and learning resources for programming, Python, data science, engineering, and more. · 🟢 2026-08-23
- [javohirmat/uzbek-legal-corpus](https://github.com/javohirmat/uzbek-legal-corpus) — Uzbek Legal Corpus (Oʻzbek huquqiy korpusi) · `CC0-1.0` 🟢 2026-11-20
- [lightbluetitan/legaldatasets-py](https://github.com/lightbluetitan/legaldatasets-py) — The legaldatasets package provides a curated collection of legal, criminal justice, and political · `GPL3` 🟢 2026-03-09
- [rohitjain-rohitjain/global-case-law-tracker](https://github.com/rohitjain-rohitjain/global-case-law-tracker) — Global Case Law Tracker · `MIT` 🟢 2026-12-06
- [eoin-obrien/courts-service-scraper](https://github.com/eoin-obrien/courts-service-scraper) — A research tool that archives written judgments published by the · `MIT` 🟢 2026-07-23
- [harshildarji/openlegaldata](https://github.com/harshildarji/openlegaldata) — Clean Open Legal Data · `MIT` 🟢 2026-05-31
- [johnisanerd/n8n-nodes-google-scholar-case-law-api](https://github.com/johnisanerd/n8n-nodes-google-scholar-case-law-api) — n8n-nodes-google-scholar-case-law-api · `MIT` 🟢 2026-06-18
- [Kroniquedubaboo/eu-ai-act-obligation-evidence-dataset](https://github.com/Kroniquedubaboo/eu-ai-act-obligation-evidence-dataset) — Open EU AI Act dataset mapping obligations to expected evidence, deadlines and audit red flags. · `Py` `CC-BY-4.` 🟢 2026-10-27
- [NavodPeiris/Sri-Lanka-Case-Law-Dataset](https://github.com/NavodPeiris/Sri-Lanka-Case-Law-Dataset) — pretty_name: Sri Lanka Case Law Dataset · `CC-BY-4.` 🟢 2026-05-01
- [rnckp/opencaselaw-client](https://github.com/rnckp/opencaselaw-client) — OpenCaseLaw Python Client · `MIT` 🟢 2026-12-07
- [zararogers338-hash/Night-Cruise-Chinese-Legal-Corpus-](https://github.com/zararogers338-hash/Night-Cruise-Chinese-Legal-Corpus-) — Night Cruise: a cleaned corpus of public Chinese legal texts. · 🟢 2026-05-28
- [advocatebhatnagar/the-legal-stack](https://github.com/advocatebhatnagar/the-legal-stack) — A curated collection of open source tools, datasets, models, and resources for the Indian legal system. · 🟢 2026-07-27
- [dacheah/aml-sanctions-law-corpus](https://github.com/dacheah/aml-sanctions-law-corpus) — AML/CTF & Financial-Sanctions Legal Corpus (Australia, United Kingdom, United States & European Union, v1) · 🟢 2026-10-15
- [rnanda17/bluelab-corpus](https://github.com/rnanda17/bluelab-corpus) — Curated corpus of nine international and EU legal instruments on marine genetic resources and access and benefit-sharing” · 🟢 2026-10-11
- [isaacus-dev/open-australian-legal-corpus-creator](https://github.com/isaacus-dev/open-australian-legal-corpus-creator) — The code used to create and update the Open Australian Legal Corpus, the first and only multijurisdictional open corpus of Australian legislative a… · `Py` `MIT` 🟡 2025-05-26
- [courtsbr/JurisMiner](https://github.com/courtsbr/JurisMiner) — Judicial decisions' miner · `R` 🟡 2025-07-16
- [allenai/s2orc](https://github.com/allenai/s2orc) — S2ORC — Semantic Scholar Open Research Corpus: 81M+ full-text academic papers (JSON), widely used for legal/scientific retrieval. · `Py` 🔴 2024-04-26
- [The-Atticus-Project/cuad](https://github.com/The-Atticus-Project/cuad) — CUAD (NeurIPS 2021) · `Py` 🔴 2023-07-13
- [wangxupeng/2019Legal-AI-Challenge-Legal-Case-Element-Recognition-solution](https://github.com/wangxupeng/2019Legal-AI-Challenge-Legal-Case-Element-Recognition-solution) — Completed this competition in collaboration with Jiang Yan(https://github.com/jy1993) and Guan Shuicheng(https://github.com/guanshuicheng). · `Py` 🔴 2024-11-06
- [Liquid-Legal-Institute/Legal-Ontologies](https://github.com/Liquid-Legal-Institute/Legal-Ontologies) — A list of selected resources, methods, and tools dedicated to legal data schemes and ontologies. · `CC-BY-SA` 🔴 2024-03-30
- [harvard-lil/capstone](https://github.com/harvard-lil/capstone) — Caselaw Access Project — scripts that turn 6.9M US court decisions into structured data. · `HTML` `MIT` 🔴 2024-09-10
- [yinhao0214/pkulaw_spider](https://github.com/yinhao0214/pkulaw_spider) — Scraper for judgments on pkulaw.cn (Peking University's legal database). · `Py` 🔴 2018-06-10
- [elenanereiss/Legal-Entity-Recognition](https://github.com/elenanereiss/Legal-Entity-Recognition) — A Dataset of German Legal Documents for Named Entity Recognition · `Py` 🔴 2022-10-19
- [thunlp/LEVEN](https://github.com/thunlp/LEVEN) — Source code and dataset for ACL2022 Findings Paper "LEVEN: A Large-Scale Chinese Legal Event Detection dataset" · `Py` 🔴 2023-08-04
- [Legal-NLP-EkStep/legal_NER](https://github.com/Legal-NLP-EkStep/legal_NER) — OpenNyAI is a mission aimed at developing open source software and datasets to catalyze the creation of AI-powered solutions to improve access to j… · `Py` `Apache` 🔴 2024-05-15
- [reglab/casehold](https://github.com/reglab/casehold) — Repository for Zheng and Guha et al., 2021, "When Does Pretraining Help? Assessing Self-Supervised Learning for Law and the CaseHOLD Dataset of 53,… · `Py` `Apache` 🔴 2023-03-27
- [ELS-RD/anonymisation](https://github.com/ELS-RD/anonymisation) — Anonymization of legal cases (Fr) based on Flair embeddings · `Py` `Apache` 🔴 2020-12-09
- [china-ai-law-challenge/CAIL2018](https://github.com/china-ai-law-challenge/CAIL2018) — Code and model submission instructions for CAIL2018, the Chinese AI and Law challenge. · `Py` `MIT` 🔴 2020-05-07
- [trusthlt/mining-legal-arguments](https://github.com/trusthlt/mining-legal-arguments) — Mining Legal Arguments in Court Decisions - Data and software · `Py` `Apache` 🔴 2023-05-15
- [regardscitoyens/the-law-factory](https://github.com/regardscitoyens/the-law-factory) — La Fabrique de la Loi / The Law Factory · `AGPL` 🔴 2020-11-20
- [FiscalNote/BillSum](https://github.com/FiscalNote/BillSum) — US Bill Summarization Corpus · `Py` 🔴 2023-08-14
- [harvard-lil/cap-examples](https://github.com/harvard-lil/cap-examples) — Examples for getting started using https://case.law · `Nb` `MIT` 🔴 2022-09-13
- [iliaschalkidis/LegalCrawler](https://github.com/iliaschalkidis/LegalCrawler) — LegalCrawler: A tool for automated scraping of English legal corpora · `Py` 🔴 2022-08-18
- [civictech-India/Indian-Law-Penal-Code-Json](https://github.com/civictech-India/Indian-Law-Penal-Code-Json) — India Law \| Indian Legal Acts \| Penal Code in JSON Format · `None` 🔴 2021-06-10
- [multilexsum/dataset](https://github.com/multilexsum/dataset) — Multi-LexSum is an abstractive summarization dataset for US Civil Rights Lawsuits · `Nb` 🔴 2022-12-15

## Benchmarks & Evaluation

Evaluation suites, benchmarks, and rubrics for legal AI.

- [harveyai/harvey-labs](https://github.com/harveyai/harvey-labs) — A benchmark built to evaluate and improve agent capabilities for supporting legal work. · `Py` `MIT` 🟢 2026-12-09
- [HazyResearch/legalbench](https://github.com/HazyResearch/legalbench) — An open science effort to benchmark legal reasoning in foundation models · `Py` 🟢 2026-03-30
- [HKUST-KnowComp/NewtonBench](https://github.com/HKUST-KnowComp/NewtonBench) — [ICLR2026] NewtonBench: Benchmarking Generalizable Scientific Law Discovery in LLM Agents · `Py` `MIT` 🟢 2026-02-27
- [prinz-ai/prinzbench](https://github.com/prinz-ai/prinzbench) — prinzbench is a private benchmark that ranks LLMs based on their ability to conduct legal research and analysis and locate obscure publicly availab… · 🟢 2026-11-28
- [XMUDeepLIT/LegalGraphRAG](https://github.com/XMUDeepLIT/LegalGraphRAG) — [ACL'26 Main] Official code for "LegalGraphRAG: Multi-Agent Graph Retrieval-Augmented Generation for Reliable Legal Reasoning". · `Py` 🟢 2026-10-31
- [notch776/law_rag_system](https://github.com/notch776/law_rag_system) — A corporate law Agent system with innovative retrieval and contextual strategies · `Py` 🟢 2026-06-28
- [param20h/PDF-Assistant-RAG](https://github.com/param20h/PDF-Assistant-RAG) — PDF-Assistant-RAG is a complete, production-ready AI document assistant that lets users upload complex PDFs, financial reports, legal contracts, an… · `Py` `MIT` 🟢 2026-08-19
- [russellbrenner/jurisd](https://github.com/russellbrenner/jurisd) — jurisd is an open, local-first research and drafting workbench for AU/NZ law. · `TS` `Apache` 🟢 2026-12-09
- [isaacus-dev/mleb](https://github.com/isaacus-dev/mleb) — The code used to evaluate embedding models on the Massive Legal Embedding Benchmark (MLEB). · `Py` `MIT` 🟢 2026-12-06
- [LEXam-Benchmark/LEXam](https://github.com/LEXam-Benchmark/LEXam) — [ICLR] This Repo provides code for evaluating LLMs on LEXam - a comprehensive benchmark evaluating AI system's legal reasoning ability with law exa… · `Py` `Apache` 🟢 2026-01-30
- [Vaquill-AI/open-legal-answer-benchmark](https://github.com/Vaquill-AI/open-legal-answer-benchmark) — Open, reproducible benchmark of US legal-answer quality. Verified questions, a standard-library scorer, and results anyone can rerun. · `Py` `MIT` 🟢 2026-09-06
- [beita6969/JusticeAxis](https://github.com/beita6969/JusticeAxis) — JusticeAxis — benchmark of 256 multimodal criminal cases from 18 countries for legal judgment reasoning (rule application vs discretion). · `MIT` 🟢 2026-10-25
- [mjyanna/legal-ai-data](https://github.com/mjyanna/legal-ai-data) — A curated collection of legal AI datasets and benchmarks, with data structures, task types, evaluation methods, and links to original resources. · 🟢 2026-11-10
- [alshehriamal1994/uk-statute-retrieval](https://github.com/alshehriamal1994/uk-statute-retrieval) — Neural Reranking for UK Statutory Retrieval · `MIT` 🟢 2026-06-07
- [raghavpli515/Legal-contract-LLM-fine-tuning-with-evaluation](https://github.com/raghavpli515/Legal-contract-LLM-fine-tuning-with-evaluation) — Legal Contract LLM: QLoRA Fine-Tuning with Before/After Evaluation · `None` 🟢 2026-10-06
- [SamirWagle/Retrieval-Augmented-Generation-Framework-for-the-Nepali-Legal-Domain-Question-Answering](https://github.com/SamirWagle/Retrieval-Augmented-Generation-Framework-for-the-Nepali-Legal-Domain-Question-Answering) — RAG framework for Nepali legal domain question answering. · `None` 🟢 2026-03-11
- [Sergey-Kit/hybrid-retrieval-over-russian-tax-law](https://github.com/Sergey-Kit/hybrid-retrieval-over-russian-tax-law) — P3 — hybrid retrieval over Russian tax law · 🟢 2026-10-28
- [coastalcph/lex-glue](https://github.com/coastalcph/lex-glue) — LexGLUE: A Benchmark Dataset for Legal Language Understanding in English · `Py` 🟡 2025-07-23
- [THUIR/LeCaRDv2](https://github.com/THUIR/LeCaRDv2) — A Large-Scale Chinese Legal Case Retrieval Dataset · `MIT` 🟡 2024-12-29
- [nguyenthai-duong/Deploying-RAG-on-Kubernetes-with-Jenkins-for-Legal-Document-Retrieval](https://github.com/nguyenthai-duong/Deploying-RAG-on-Kubernetes-with-Jenkins-for-Legal-Document-Retrieval) — Built and deployed scalable LLM retrieval APIs on a hybrid GCP architecture with full CI/CD, IaC, and monitoring · `Nb` 🟡 2025-08-10
- [AbhaySingh71/AI-Lawyer-RAG-with-Deepseek](https://github.com/AbhaySingh71/AI-Lawyer-RAG-with-Deepseek) — AI Lawyer is an intelligent reasoning legal assistant powered by DeepSeek , Ollama RAG and LangChain, designed to streamline legal research and doc… · `Py` `MIT` 🟡 2025-07-15
- [CSHaitao/LexRAG](https://github.com/CSHaitao/LexRAG) — Benchmarking Retrieval-Augmented Generation in Multi-Turn Legal Consultation Conversation · `Py` 🟡 2025-03-03
- [open-compass/LawBench](https://github.com/open-compass/LawBench) — Benchmarking Legal Knowledge of Large Language Models · `Py` `Apache` 🔴 2023-11-13
- [myx666/LeCaRD](https://github.com/myx666/LeCaRD) — A Chinese legal case retrieval dataset. · `Py` `MIT` 🔴 2024-01-02
- [harvard-lil/olaw](https://github.com/harvard-lil/olaw) — AI + Legal APIs: A Tool-Based Retrieval Augmented Generation Workbench for Legal AI UX Research. · `JS` `MIT` 🔴 2024-10-29
- [bukosabino/justicio](https://github.com/bukosabino/justicio) — Retrieval-based assistant for Spain's official gazette (BOE), built on legal BOE data. · `HTML` `MIT` 🔴 2024-07-17
- [CSHaitao/LexEval](https://github.com/CSHaitao/LexEval) — LexEval: A Comprehensive Benchmark for Evaluating Large Language Models in Legal Domain · `Py` `MIT` 🔴 2024-10-30
- [lixx21/legal-document-assistant](https://github.com/lixx21/legal-document-assistant) — A Retrieval-Augmented Generation (RAG) application for querying legal documents. · `Nb` 🔴 2024-09-08
- [Dai-shen/LAiW](https://github.com/Dai-shen/LAiW) — LAiW: A Chinese Legal Large Language Models Benchmark · `Py` `MIT` 🔴 2024-07-03
- [TilmanLudewigtHaufe/GraphAugmented-Legal-RAG](https://github.com/TilmanLudewigtHaufe/GraphAugmented-Legal-RAG) — Create a knowledge graph out of unstructed legal text - use said knowledge graph in a graph augmented retrieval augmented generation pipeline · `Py` 🔴 2024-09-22

## MCP Servers

Model Context Protocol servers exposing legal data and tools to any MCP-capable agent.

- [chrisryugj/korean-law-mcp](https://github.com/chrisryugj/korean-law-mcp) — MCP server that lets an AI look up Korean statutes and court precedents from the Ministry of Government Legislation's original texts and verify the… · `TS` `MIT` 🟢 2026-12-09
- [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) — Devnors Data MCP server for Claude, Cursor and WorkBuddy: exposes court judgments, statutes, law articles, company registry, annual reports and mor… · `Py` `MIT` 🟢 2026-09-15
- [openaccountants/openaccountants](https://github.com/openaccountants/openaccountants) — Open tax skills for AI: 2,000+ skills for 190+ countries and states, every figure cited to the law. Works in ChatGPT, Claude, Cursor and any MCP cl… · `HTML` `AGPL` 🟢 2026-12-09
- [aa0101181514/tw-legal-rag](https://github.com/aa0101181514/tw-legal-rag) — Dr.Legal: a Taiwan-law MCP server and CLI searching 22.89 million court judgments, statute provisions, administrative interpretations and labour ru… · `Py` 🟢 2026-12-08
- [ilhamfp/pasal](https://github.com/ilhamfp/pasal) — Pasal.id - The first open, AI-native Indonesian legal platform. MCP server + REST API + web app giving AI grounded access Indonesian laws. · `TS` `AGPL` 🟢 2026-03-01
- [lawchat-oss/mcp-taiwan-legal-db](https://github.com/lawchat-oss/mcp-taiwan-legal-db) — Taiwan Judicial Yuan judgments plus the national statutes database, as an MCP server any MCP-capable agent can query. · `Py` `MIT` 🟢 2026-10-21
- [AI-WorkDeck/aiworkdeck](https://github.com/AI-WorkDeck/aiworkdeck) — Open-source AI workspace for legal and document work: native Word tracked changes, linked sources, Git history, local MCP server and a plugin SDK. · `JS` `AGPL` 🟢 2026-12-09
- [duhu2000/dsh-mcp-connector](https://github.com/duhu2000/dsh-mcp-connector) — MCP Connector for DeepSeek Harness: a data marketplace connecting enterprise, financial, legal, patent and research data. · `JS` `MIT` 🟢 2026-12-09
- [ThomasMoreAI/legal-skills-open](https://github.com/ThomasMoreAI/legal-skills-open) — Open library of legal AI skills (SKILL.md) for MCP-compatible agents — 18,000+ skills, 54 jurisdictions, 410+ plugins, Apache-2.0. · `Py` `Apache` 🟢 2026-10-12
- [akunikkola/claude-for-legal-finland](https://github.com/akunikkola/claude-for-legal-finland) — Avoimen lähdekoodin Claude-skillit ja -plugarit suomalaiseen juridiseen työhön — Finnish legal skills & plugins for Claude (Finlex, oik.ai, KKO/KHO) · `JS` `MIT` 🟢 2026-10-11
- [crane-in-clear-sky/WorkWit-AI-Agent](https://github.com/crane-in-clear-sky/WorkWit-AI-Agent) — WorkWit: a self-hosted, open-source (MIT) enterprise AI Agent platform for office automation — built-in contract review & resume screening, 40+ ski… · `Py` 🟢 2026-08-27
- [ZongziForu/cn-law-hub](https://github.com/ZongziForu/cn-law-hub) — Chinese legal research agent skill that retrieves specific statute provisions from 10 official sources and verifies they are currently in force. · `Py` `Apache` 🟢 2026-10-15
- [UpstageAI/korean-tax-calc-mcp](https://github.com/UpstageAI/korean-tax-calc-mcp) — Korean tax calculator MCP server: corporate, income and VAT tax, non-resident withholding, foreign worker flat tax, expat cost recharge, foreign su… · `Py` `MIT` 🟢 2026-12-04
- [ayunis-core/ayunis-legal-mcp](https://github.com/ayunis-core/ayunis-legal-mcp) — An MCP server for German legal codes · `Py` `MIT` 🟢 2026-11-08
- [i-dot-ai/lex](https://github.com/i-dot-ai/lex) — UK legal API for AI agents and researchers. · `Py` `MIT` 🟢 2026-12-06
- [jonashertner/opencaselaw](https://github.com/jonashertner/opencaselaw) — Open Swiss legal corpus + MCP server: 1M+ court decisions (1875–today), 24k laws, 10M-edge citation graph, 45 MCP tools. · `Py` `MIT` 🟢 2026-12-09
- [mazulo/leis-mcp](https://github.com/mazulo/leis-mcp) — Servidor MCP para buscar e citar a legislação brasileira no Claude e em qualquer assistente de IA: texto exato de 1,2 milhão de normas (CF, CLT, CD… · `Py` `MIT` 🟢 2026-12-07
- [JustVugg/judicex](https://github.com/JustVugg/judicex) — Open-source Legal AI workspace for evidence-grounded legal drafting, matter analysis and verifiable answers. · `Py` `Apache` 🟢 2026-05-16
- [Mahender22/legal-mcp](https://github.com/Mahender22/legal-mcp) — The first comprehensive US legal MCP server -- case law, citations, practice management, and court filings for AI assistants · `Py` `MIT` 🟢 2026-06-19
- [open-agreements/open-agreements](https://github.com/open-agreements/open-agreements) — Open, primary-source-backed U.S. legal content — practice guides, 50-state surveys, reviewer checklists, and standard agreement templates. · `TS` `Apache` 🟢 2026-12-09
- [msmahdinejad/iran-bourse-mcp](https://github.com/msmahdinejad/iran-bourse-mcp) — MCP server giving AI agents complete Tehran Stock Exchange (TSETMC) and Codal data: quotes, order book, tick trades, real/legal flow, shareholders,… · `Py` `MIT` 🟢 2026-12-02
- [fedec65/bettercallclaude](https://github.com/fedec65/bettercallclaude) — A powerful plugin for Claude Cowork Desktop, designed specifically for Swiss legal professionals. · `JS` `AGPL` 🟢 2026-11-28
- [agentic-ops/legal-mcp](https://github.com/agentic-ops/legal-mcp) — A comprehensive MCP Server for legal workflows - seeking legal professionals for case study collaboration · `Py` `AGPL` 🟢 2026-07-17
- [LexCraft-IT/mcp-legal-it](https://github.com/LexCraft-IT/mcp-legal-it) — Server MCP + plugin per il diritto italiano · `Apache` 🟢 2026-12-02
- [veronica-builds/emilie](https://github.com/veronica-builds/emilie) — Swiss sovereign legal AI. Fork of Mike, extended with MCP client and local model support (Apertus). Named after Emilie Kempin-Spyri. · `TS` `AGPL` 🟢 2026-08-25
- [georgejeffers/uk-case-law-mcp-server](https://github.com/georgejeffers/uk-case-law-mcp-server) — UK Case Law MCP Server · 🟢 2025-12-28
- [Ansvar-Systems/EU_compliance_MCP](https://github.com/Ansvar-Systems/EU_compliance_MCP) — EU focused compliance MCP server · `TS` `Apache` 🟢 2026-07-22
- [scvcoder/korean-law-alio-mcp](https://github.com/scvcoder/korean-law-alio-mcp) — MCP server that searches, compares and analyses public-institution internal rules from Korea's National Law Information Centre and ALIO. · `MIT` 🟢 2026-09-13
- [numikel/law-scrapper-mcp](https://github.com/numikel/law-scrapper-mcp) — A comprehensive Model Context Protocol (MCP) server for accessing and analyzing Polish legal acts from the Sejm API, enabling AI-powered legal rese… · `Py` `MIT` 🟢 2026-12-09
- [paulieb89/uk-legal-mcp](https://github.com/paulieb89/uk-legal-mcp) — Maintained by BOUCH — private hosting, custom tools and setup: paul@bouch.dev · bouch.dev/products/uk-legal-mcp · `MIT` 🟢 2026-11-19
- [brunoflma/jurisprudenciaia-mcp](https://github.com/brunoflma/jurisprudenciaia-mcp) — JurisprudênciaIA MCP · `None` 🟢 2026-11-20
- [matematicsolutions/patron](https://github.com/matematicsolutions/patron) — Local-first AI workspace for law firms: case files stay on your machine, local or chosen cloud model, hash-chained audit trail with its own verifier. · `TS` `AGPL` 🟢 2026-11-16
- [Travis-Prall/court-listener-mcp](https://github.com/Travis-Prall/court-listener-mcp) — CourtListener ++ MCP Server · `Py` 🟢 2026-11-26
- [aaked-app/aakd](https://github.com/aaked-app/aakd) — Open-source, self-hosted AI-native contract lifecycle management (CLM) for contract operations. · `TS` `AGPL` 🟢 2026-09-10
- [THUboran/china-law-mcp](https://github.com/THUboran/china-law-mcp) — MCP server for Chinese statutory provisions — so an AI cites real articles instead of inventing them. · `MIT` 🟢 2026-11-03
- [Vaquill-AI/vaquill-mcp](https://github.com/Vaquill-AI/vaquill-mcp) — MCP server for Vaquill legal research API. Covers US federal + 50-state law (USC, CFR, state legislation, CourtListener case law) · `Py` `MIT` 🟢 2026-12-10
- [DefendTheDisabled/courtlistener-mcp](https://github.com/DefendTheDisabled/courtlistener-mcp) — CourtListener MCP Server · `MIT` 🟢 2026-03-07
- [alperu/soundsuite](https://github.com/alperu/soundsuite) — Local-first AI document intelligence for legal case management. 14 MCP tools, semantic search, OCR, and a draft editor — all running on your machine. · `TS` 🟢 2026-11-20
- [matematicsolutions/br-eli-mcp](https://github.com/matematicsolutions/br-eli-mcp) — MCP server for Brazilian law - 8 keyless open-data APIs: Camara/Senado bills and statutes, DataJud CNJ, STJ, TST (3. · `Py` `Apache` 🟢 2026-11-21
- [Vaquill-AI/courtlistener-mcp](https://github.com/Vaquill-AI/courtlistener-mcp) — CourtListener MCP Server · `MIT` 🟢 2026-09-06
- [cyanheads/courtlistener-mcp-server](https://github.com/cyanheads/courtlistener-mcp-server) — @cyanheads/courtlistener-mcp-server · `Apache` 🟢 2026-11-21
- [saidsurucu/yargi-mcp](https://github.com/saidsurucu/yargi-mcp) — MCP Server For Turkish Legal Databases · 🟢 2026-10-28
- [duhu2000/qcc-mcp-legal-oauth](https://github.com/duhu2000/qcc-mcp-legal-oauth) — OAuth MCP plugin for Qichacha legal and company data, built for DeepSeek Harness. · `MIT` 🟢 2026-11-09
- [Vaquill-AI/integrations](https://github.com/Vaquill-AI/integrations) — MCP servers and integrations for Vaquill - CourtListener, CanLII, chatbots, Slack, Discord, WordPress bots, and more. · `JS` 🟢 2026-09-06
- [Ansvar-Systems/French-law-mcp](https://github.com/Ansvar-Systems/French-law-mcp) — MCP server for French legislation (Code civil, Code pénal, Code du travail) · `TS` `Apache` 🟢 2026-07-07
- [cyanheads/finland-law-mcp-server](https://github.com/cyanheads/finland-law-mcp-server) — @cyanheads/finland-law-mcp-server · `Apache` 🟢 2026-12-07
- [directcase/legal-mcp](https://github.com/directcase/legal-mcp) — Legal MCP server for national and EU law: DirectCase Legal Search · `Apache` 🟢 2026-12-04
- [DrBaher/compare-cli](https://github.com/DrBaher/compare-cli) — Clause-aware drift detection between two contract versions — a pre-signature gate for legal teams and agent pipelines. · `JS` `MIT` 🟢 2026-08-03
- [eoylab/jftc-actions](https://github.com/eoylab/jftc-actions) — Dataset and MCP server for Japan Fair Trade Commission cease-and-desist orders and competition-law recommendations: 361 records, source URL on ever… · `JS` `MIT` 🟢 2026-11-18
- [matematicsolutions/mcp-eu-compliance](https://github.com/matematicsolutions/mcp-eu-compliance) — Offline MCP corpus of EU law (EUR-Lex full text via local SQLite FTS5, verbatim zero-LLM): 14 digital, data and cyber regulations - GDPR, AI Act, D… · `TS` `MIT` 🟢 2026-10-13
- [matematicsolutions/mcp-eu-sparql](https://github.com/matematicsolutions/mcp-eu-sparql) — MCP server for EU legislation and 57k+ CJEU rulings via the Publications Office SPARQL endpoint (EUR-Lex / Cellar), plus national data-protection d… · `TS` `MIT` 🟢 2026-10-13
- [nulegal-startup/recht-mcp](https://github.com/nulegal-startup/recht-mcp) — An MCP server for German law: federal statutes and regulations, the Landesrecht · `AGPL` 🟢 2026-11-01
- [pakistancaselaw/pakistan-case-law-mcp](https://github.com/pakistancaselaw/pakistan-case-law-mcp) — Pakistan Case Law — MCP server · `MIT` 🟢 2026-11-04
- [CSOAI-ORG/cobol-bridge-mcp](https://github.com/CSOAI-ORG/cobol-bridge-mcp) — 🌉 Maps Mainframe records into AI-governance evidence — EU AI Act Art. 12 audit + Ed25519-signed. · `Py` `MIT` 🟢 2026-11-16
- [DrBaher/contract-ops-mcp](https://github.com/DrBaher/contract-ops-mcp) — One MCP server for the whole contract-ops CLI suite — connect once, drive all nine local-first CLIs as agent tools. Signing stays human-gated. · `JS` `MIT` 🟢 2026-07-16
- [DrBaher/sign-cli](https://github.com/DrBaher/sign-cli) — Agent-first e-signature CLI. Fully-offline PAdES signer (PKCS#7) — no signup — or hosted providers. · `TS` `MIT` 🟢 2026-07-13
- [eoylab/keihyo-cases](https://github.com/eoylab/keihyo-cases) — Machine-readable dataset of Japanese advertising-law enforcement actions (cease-and-desist and surcharge payment orders), with an MCP server. · `JS` `MIT` 🟢 2026-11-18
- [jurisatlas/cz-legal-mcp](https://github.com/jurisatlas/cz-legal-mcp) — ← All JurisAtlas Jurisdictions · Unified Multi-Country Installer · Interactive Setup Guide · `MIT` 🟢 2026-12-01
- [jurisatlas/pl-legal-mcp](https://github.com/jurisatlas/pl-legal-mcp) — ← All JurisAtlas Jurisdictions · Unified Multi-Country Installer · Interactive Setup Guide · `MIT` 🟢 2026-12-01
- [jurisatlas/pt-legal-mcp](https://github.com/jurisatlas/pt-legal-mcp) — ← All JurisAtlas Jurisdictions · Unified Multi-Country Installer · Interactive Setup Guide · `MIT` 🟢 2026-12-01
- [kvasir-legal/kvasir-mcp](https://github.com/kvasir-legal/kvasir-mcp) — MCP server for verifiable German, Austrian, Swiss & EU law — resolve, search and verify legal citations against the official sources. · 🟢 2026-11-24
- [yoda-digital/mcp-cerebra-legal-server](https://github.com/yoda-digital/mcp-cerebra-legal-server) — Cerebra Legal MCP Server · `TS` 🟡 2025-03-24
- [khizar-anjum/courtlistener-mcp](https://github.com/khizar-anjum/courtlistener-mcp) — An mcp for courtlistener · `TS` `MIT` 🟡 2025-09-08

## Agent Skills & Prompt Packs

Reusable SKILL.md / prompt packages encoding legal procedures.

- [zubair-trabzada/ai-legal-claude](https://github.com/zubair-trabzada/ai-legal-claude) — AI Legal Assistant skill for Claude Code. · `Py` 🟢 2026-03-27
- [evolsb/claude-legal-skill](https://github.com/evolsb/claude-legal-skill) — AI-powered contract review skill with CUAD risk detection, market benchmarks, and lawyer-ready redlines. Works with Claude Code, Codex, Cursor, and… · `MIT` 🟢 2026-07-23
- [shawnpang/startup-founder-skills](https://github.com/shawnpang/startup-founder-skills) — AI agent skills for tech startup founders — fundraising, sales, product, recruiting, engineering, legal, ops, and growth. · `MIT` 🟢 2026-03-16
- [nevillegrech/gigahorse-toolchain](https://github.com/nevillegrech/gigahorse-toolchain) — A binary lifter and analysis framework for Ethereum smart contracts · `HTML` 🟢 2026-12-09
- [CSlawyer1985/contract-review-pro](https://github.com/CSlawyer1985/contract-review-pro) — Contract review skill built on a structured review methodology, aimed at Chinese legal practitioners. · `Py` 🟢 2026-08-14
- [rohasnagpal/legal-ai-skills](https://github.com/rohasnagpal/legal-ai-skills) — Set Up an AI-Powered Full-Service Law Firm in 90 Seconds · `JS` `MIT` 🟢 2026-12-07
- [CSlawyer1985/china-lawyer-analyst](https://github.com/CSlawyer1985/china-lawyer-analyst) — ⚖️ China Lawyer Analyst Skill · `None` 🟢 2026-02-02
- [apiotrowski-afk/commercial-legal-pl](https://github.com/apiotrowski-afk/commercial-legal-pl) — Polish Commercial Legal · `Apache` 🟢 2026-12-06
- [MiaoQichuan/new-litigation-visualization](https://github.com/MiaoQichuan/new-litigation-visualization) — Make the law visible — turns litigation material into visual form. · `AGPL` 🟢 2026-12-07
- [zh-xx/legal-assistant-skills](https://github.com/zh-xx/legal-assistant-skills) — AI assistant skills for legal work. Compatible with Claude Code, Codex, and other platforms. · `Py` `Apache` 🟢 2026-04-18
- [Golden2002/legal-research-skill](https://github.com/Golden2002/legal-research-skill) — Legal research agent skill for Cursor, Claude Code, OpenCode and similar tools — systematic statute lookup and organisation for both laypeople and… · `Py` `MIT` 🟢 2026-08-28
- [xiaodingfeng/contract-review](https://github.com/xiaodingfeng/contract-review) — Web app for Chinese-language contract review: upload, AI pre-analysis, configurable review points, OnlyOffice online preview and editing, knowledge… · `JS` `MIT` 🟢 2026-08-05
- [usyd-blockchain/vandal](https://github.com/usyd-blockchain/vandal) — Static program analysis framework for Ethereum smart contract bytecode. · `Py` `BSD-3-Cl` 🟢 2026-04-13
- [he-yufeng/ContractGuard](https://github.com/he-yufeng/ContractGuard) — Upload any contract → get red flags, unfair terms, and plain-English explanations in seconds. · `MIT` 🟢 2026-10-22
- [AlphaMao1/AlphaMao_Skills](https://github.com/AlphaMao1/AlphaMao_Skills) — Ready-to-use AI agent skills for formal contract review, creator tracking, structured thinking, multi-week learning, UI showreels, and everyday wor… · `Py` `MIT` 🟢 2026-12-08
- [pa1nrui1/legal-skills](https://github.com/pa1nrui1/legal-skills) — Chinese legal workflow skills for AI agents · `Py` `MIT` 🟢 2026-07-03
- [paveldevyatov/refund-anything-ai-prompt](https://github.com/paveldevyatov/refund-anything-ai-prompt) — AI prompt & agent skill that gets your money back — subscriptions, digital purchases, bookings. Polite letter first, legal escalation second. 45+ j… · `MIT` 🟢 2026-10-06
- [wesky820/china-law-case-analysis-skills](https://github.com/wesky820/china-law-case-analysis-skills) — Skills for Chinese same-type case (leipan) analysis, built on the leipan adjudication method and case libraries. · 🟢 2026-07-30
- [Vaquill-AI/ms-word-addin](https://github.com/Vaquill-AI/ms-word-addin) — Open Source Legal AI assistant for MS Word as Plugin - contract review, playbooks, drafting, and legal research task-pane add-in. · `TS` `Apache` 🟢 2026-10-01
- [sboghossian/master-claude-for-legal](https://github.com/sboghossian/master-claude-for-legal) — Master skill pack for legal teams using Claude. · 🟢 2026-05-18
- [bcefghj/multi-agent-contract-review](https://github.com/bcefghj/multi-agent-contract-review) — Multi-agent intelligent contract review system in Python, Java and Go. · `Py` `Apache` 🟢 2026-04-05
- [yuc16/PatentRadar](https://github.com/yuc16/PatentRadar) — Takes a patent publication number and returns a competitor infringement report: element-by-element technical comparison table, clickable evidence U… · `None` 🟢 2026-08-29
- [NEU-ZHA/legal-ai-skills](https://github.com/NEU-ZHA/legal-ai-skills) — Open-source legal AI agent skills for PKULaw, citations, and DOCX workflows · `Py` `MIT` 🟢 2026-11-25
- [borghei/AI-Skills-German-Law](https://github.com/borghei/AI-Skills-German-Law) — AI skills for German legal practice and EU compliance. · `HTML` 🟢 2026-12-03
- [lsj4232/KR_PATENT_SKILL](https://github.com/lsj4232/KR_PATENT_SKILL) — 24 agent skills and document/drawing tools for Korean patent drafting: invention-disclosure review, claims and specification drafting, consistency… · `MIT` 🟢 2026-11-20
- [evolsb/legal-redline-tools](https://github.com/evolsb/legal-redline-tools) — Generate tracked-changes Word docs and redline PDFs from a contract review, the same deliverables lawyers actually send. · `Py` `MIT` 🟢 2026-07-23
- [kimlawtech/korean-contracts](https://github.com/kimlawtech/korean-contracts) — AI tool that drafts contracts automatically for Korean businesses. · 🟢 2026-08-29
- [vivy-yi/Greater-China-Legal](https://github.com/vivy-yi/Greater-China-Legal) — Agent skills for Greater China legal work, adapted from Anthropic's claude-for-legal, covering mainland China, Hong Kong, Macau, Taiwan and Singapo… · 🟢 2026-08-20
- [harvard-lil/lawskills-hub](https://github.com/harvard-lil/lawskills-hub) — A collection of AI agent skills for legal education · `HTML` 🟢 2026-10-16
- [betobetico/claude-para-abogados](https://github.com/betobetico/claude-para-abogados) — Agentes legales de IA para derecho español — Adaptación de claude-for-legal de Anthropic al ordenamiento jurídico español. · `Py` `Apache` 🟢 2026-09-30
- [CSlawyer1985/legal-skillhub](https://github.com/CSlawyer1985/legal-skillhub) — Legal SkillHub: an aggregation site for legal agent skills. · `None` 🟢 2026-09-23
- [CSlawyer1985/excellent-judgment-doc-skill](https://github.com/CSlawyer1985/excellent-judgment-doc-skill) — Assists with generating Chinese court judgments and assessing their quality. · `None` 🟢 2026-02-08
- [lowtidebuild/contract-review](https://github.com/lowtidebuild/contract-review) — Contract Review Agent · `Py` `Apache` 🟢 2026-07-24
- [codearranger/claude-legal](https://github.com/codearranger/claude-legal) — A Claude Code / Cowork marketplace of plugins for preparing U.S. court documents, organized one plugin per state plus a shared plugin for federal law. · 🟢 2026-10-10
- [yxk-lawyer/litigation-prep-skill-cn](https://github.com/yxk-lawyer/litigation-prep-skill-cn) — Company Litigation Case Guide for China · `None` 🟢 2026-06-13
- [autodevx/legal-skills](https://github.com/autodevx/legal-skills) — Skills de IA para operações jurídicas no Brasil. · `MIT` 🟢 2026-10-23
- [AniketTati/draft-legal](https://github.com/AniketTati/draft-legal) — The open-source alternative to Ironclad + Harvey. · 🟢 2026-10-02
- [lilialla/legal-document-format-skill](https://github.com/lilialla/legal-document-format-skill) — Hands Word templates to Claude Code, Codex or any compatible agent so the AI drafts, batch-processes and validates legal documents against the temp… · `MIT` 🟢 2026-05-29
- [andy-viera/contractorsUy](https://github.com/andy-viera/contractorsUy) — A tool that streamlines the transition from employment to independent contracting for software developers. · `GPL3` 🟢 2026-03-01
- [maiconfuhr/direito-familiar-imobiliario](https://github.com/maiconfuhr/direito-familiar-imobiliario) — Skill para Claude Code que orienta pessoas leigas em casos brasileiros de direito imobiliário (regularização, usucapião, REURB) e direito de famíli… · `Py` 🟢 2026-05-23
- [falltwo/Contract-compliance-agent](https://github.com/falltwo/Contract-compliance-agent) — Contract Compliance Agent · `MIT` 🟢 2026-10-11
- [zj-ai-lab/shuanglv-legal-skills](https://github.com/zj-ai-lab/shuanglv-legal-skills) — Lets an AI agent work through facts, evidence, law, strategy and drafting in the order a lawyer would. · 🟢 2026-08-20
- [Themis-Legal-Framework/themis-skills](https://github.com/Themis-Legal-Framework/themis-skills) — Themis Skills: Litigation Pleadings · `MIT` 🟢 2025-12-28
- [beatricemalatesta99/contract-review-agent](https://github.com/beatricemalatesta99/contract-review-agent) — Contract Review Agent — Prototype · `MIT` 🟢 2026-04-27
- [ypatel39-commits/c2-contract-risk](https://github.com/ypatel39-commits/c2-contract-risk) — C2 - LLM Contract Clause Risk Engine · `MIT` 🟢 2026-05-01
- [Vlad1343/ContractLawAI-UK](https://github.com/Vlad1343/ContractLawAI-UK) — ⚖️ Offline AI Legal Research Assistant for UK Contract Law · `None` 🟢 2026-02-14
- [GPTScan/GPTScan](https://github.com/GPTScan/GPTScan) — ICSE'24 GPTScan: Detecting Logic Vulnerabilities in Smart Contracts by Combining GPT with Program Analysis · `Jv` `AGPL` 🟡 2024-12-11
- [qingyun1022/smart_contract_reviewer](https://github.com/qingyun1022/smart_contract_reviewer) — AI contract analysis tool that flags risky clauses, gives legal suggestions and generates structured review reports for legal professionals and com… · `Py` 🟡 2025-05-14
- [JKerbin/SCO-Smart-Contract-Obfuscation-Tool](https://github.com/JKerbin/SCO-Smart-Contract-Obfuscation-Tool) — A visualized, highly integrated, all-in-one code obfuscation tool specifically for smart contract source code. · `Vue` `Apache` 🟡 2025-03-23
- [deftio/provisional-patent-template](https://github.com/deftio/provisional-patent-template) — A Provisional Patent Template for Inventors · 🟡 2025-09-15
- [LexPredict/lexpredict-lexnlp](https://github.com/LexPredict/lexpredict-lexnlp) — LexNLP — open-source NLP library for legal and regulatory text (extract dates, amounts, citations, definitions). · `Nb` `AGPL` 🔴 2024-05-27
- [ttttccxxui/legal-prompts-for-gpt](https://github.com/ttttccxxui/legal-prompts-for-gpt) — An opensource legal prompts · `MIT` 🔴 2023-03-15
- [muellerberndt/smashing-smart-contracts](https://github.com/muellerberndt/smashing-smart-contracts) — Writings on symbolic-execution-based security analysis of EVM smart contracts. · `HTML` 🔴 2019-08-12
- [LouisTsai-Csie/awesome-smart-contract-analysis-tools](https://github.com/LouisTsai-Csie/awesome-smart-contract-analysis-tools) — A curated list of awesome smart contract analysis tools · 🔴 2024-03-30
- [ConsenSysDiligence/mythx-cli](https://github.com/ConsenSysDiligence/mythx-cli) — A command line interface for the MythX smart contract security analysis API · `Py` `MIT` 🔴 2024-03-20
- [smartbugs/smartbugs-results](https://github.com/smartbugs/smartbugs-results) — This repository contains the RAW results of the vulnerability analysis of 9 tools on 47,587 smart contracts. · `Apache` 🔴 2020-07-24
- [DependableSystemsLab/SolidiFI](https://github.com/DependableSystemsLab/SolidiFI) — SolidiFI is an automated and systematic framework for evaluating smart contracts' static analysis tools via Bug Injection · `Soli` 🔴 2024-02-03
- [crytic/diffusc](https://github.com/crytic/diffusc) — Experimental tool to ease the review of smart contracts upgrades · `Soli` `AGPL` 🔴 2024-03-25
- [Gingernaut/Robot-Lawyer](https://github.com/Gingernaut/Robot-Lawyer) — A friendly chatbot to help generate legal documents. Won CourtHack2016. · `CSS` `MIT` 🔴 2017-10-04
- [gasgauge/gasgauge.github.io](https://github.com/gasgauge/gasgauge.github.io) — This is the official website for Gas Gauge: A Security Analysis Tool for Smart Contract Out-of-Gas Vulnerabilities · `Soli` `GPL3` 🔴 2021-05-06
- [block42-blockchain-company/smart-wedding-contract](https://github.com/block42-blockchain-company/smart-wedding-contract) — Smart Wedding Contract 🤵👰 · `MIT` 🔴 2019-07-23
- [ahmetkumass/contract-analyzer](https://github.com/ahmetkumass/contract-analyzer) — This package provides a RAG system for contract analysis using the Meta-Llama-3-8B-Instruct model. · `None` 🔴 2024-10-07

## Retrieval & Citation Tooling

Citation parsing, verification, legal search, and RAG infrastructure.

- [mhfed/vn-law-check](https://github.com/mhfed/vn-law-check) — Open-source compliance audit for Vietnamese websites and apps. Bảo AI coding agent rà soát các rủi ro pháp lý theo luật Việt Nam và gợi ý chỗ cần sửa · 🟢 2026-12-09
- [thomasunise/casecite](https://github.com/thomasunise/casecite) — CaseCite is an open-source, self-hosted legal RAG caselaw research & document analysis platform. · `Py` `Apache` 🟢 2026-11-05
- [lawglance/lawglance](https://github.com/lawglance/lawglance) — A free open source RAG based AI legal assistant. · `Nb` `Apache` 🟢 2026-09-21
- [freelawproject/eyecite](https://github.com/freelawproject/eyecite) — Find legal citations in any block of text · `Py` `BSD-2-Cl` 🟢 2026-12-01
- [sybil-solutions/all-historical-evidence-of-jesus-christ](https://github.com/sybil-solutions/all-historical-evidence-of-jesus-christ) — Evidence archive for Jesus of Nazareth: research dossier (PDF), New Testament, gnostic and extracanonical gospels, church fathers, ancient witnesse… · `Py` 🟢 2026-10-27
- [Ali-Marandi/FinLegal-Chat](https://github.com/Ali-Marandi/FinLegal-Chat) — AI-Powered Chatbot for Financial Legal Document Analysis · `Py` 🟢 2026-08-26
- [run-llama/legal-kb](https://github.com/run-llama/legal-kb) — Knowledge base for your legal documents. An Index v2 demo · `TS` 🟢 2026-11-03
- [hoorangyee/LRAGE](https://github.com/hoorangyee/LRAGE) — A framework for evaluating RAG pipelines, specifically adapted for the legal domain. · `Py` `MIT` 🟢 2026-07-03
- [cakho6179/AI_RAG_LEGAL](https://github.com/cakho6179/AI_RAG_LEGAL) — LegalRAG — Trợ lý Pháp lý AI cho Việt Nam · `Py` 🟢 2026-08-10
- [AI4CharityPL/kancelaria-lex](https://github.com/AI4CharityPL/kancelaria-lex) — Fully local AI for Polish legal case files - zero fabricated citations by construction. Free; please support a Wroclaw animal shelter instead. · `Py` `MIT` 🟢 2026-08-23
- [raindrum/citeurl](https://github.com/raindrum/citeurl) — an extensible tool to generate hyperlinks from legal citations · `Py` `MIT` 🟢 2026-09-25
- [miles2005-web/eu-ai-act-legal-rag-prototype](https://github.com/miles2005-web/eu-ai-act-legal-rag-prototype) — EU Digital Regulation Assessment Platform · `MIT` 🟢 2026-08-02
- [mikeethanh/Vietnamese-Legal-Chatbot-RAG-System](https://github.com/mikeethanh/Vietnamese-Legal-Chatbot-RAG-System) — Vietnamese Legal Chatbot RAG System 🏛️ · `MIT` 🟢 2026-03-23
- [wahidur028/Legal-Query-RAG](https://github.com/wahidur028/Legal-Query-RAG) — Legal Query RAG (LQ-RAG) · `None` 🟢 2026-09-01
- [kgoyal15/dapei-legal-rag](https://github.com/kgoyal15/dapei-legal-rag) — DAPEI: Definition-Aware Pre-Embedding Injection for Legal Contract Retrieval · `None` 🟢 2026-05-12
- [Nimistu/nimistu-estonia-case-law-citations](https://github.com/Nimistu/nimistu-estonia-case-law-citations) — Estonian Case-Law Citation Network · `CC-BY-SA` 🟢 2026-11-30
- [ShannonLeeYuehErn/SG-LegalCite](https://github.com/ShannonLeeYuehErn/SG-LegalCite) — SG-LegalCite: A Principle-Augmented Benchmark for Legal Citation Retrieval in Singapore Law · `MIT` 🟢 2026-10-31
- [yabooung/jp-law-citation-graph](https://github.com/yabooung/jp-law-citation-graph) — Citation graph for Japanese law — a knowledge graph of how Japanese statutes and cases cite each other. · `Apache` 🟢 2026-12-04
- [Somnath1998g/LegalMind-Qwen3-Hybrid-RAG](https://github.com/Somnath1998g/LegalMind-Qwen3-Hybrid-RAG) — Developed an end-to-end Legal NLP and Generative AI pipeline for 7,973 Indian and UK court judgments, covering data validation, leakage-safe splitting · `None` 🟢 2026-10-17
- [zeroentropy-ai/legalbenchrag](https://github.com/zeroentropy-ai/legalbenchrag) — This is the repo for the LegalBench-RAG Paper: https://arxiv.org/abs/2408.10343. · `Py` `MIT` 🟡 2025-05-30
- [Azure-Samples/graphrag-legalcases-postgres](https://github.com/Azure-Samples/graphrag-legalcases-postgres) — Legal Research Copilot Example Solution built with Generative AI capabilities of PostgreSQL on Azure · `Nb` `MIT` 🟡 2025-03-06
- [meowwkhoa/End-To-End-Agentic-RAG-Workflow-for-Answering-Vietnamese-Legal-Traffic-questions](https://github.com/meowwkhoa/End-To-End-Agentic-RAG-Workflow-for-Answering-Vietnamese-Legal-Traffic-questions) — Deploying an Agentic RAG workflow on K8s with Jenkins for answering Vietnamese Traffic Law questions · `Nb` 🟡 2025-04-02
- [gaeldatascience/iattorney-french-legal-rag](https://github.com/gaeldatascience/iattorney-french-legal-rag) — IAttorney – French Legal RAG Assistant · `MIT` 🟡 2025-08-06
- [Park-Hip/Legal-RAG-Chatbot](https://github.com/Park-Hip/Legal-RAG-Chatbot) — A Retrieval-Augmented Generation (RAG) chatbot that provides reliable legal advice sourced directly from official legal texts. · `None` 🟡 2025-08-23
- [neo4j-product-examples/graphrag-contract-review](https://github.com/neo4j-product-examples/graphrag-contract-review) — Demonstration an contract review Agent · `Py` `Apache` 🔴 2024-11-02
- [adelevie/walverine](https://github.com/adelevie/walverine) — Extract case law citations with Node · `JS` 🔴 2014-05-07

## Document Processing

OCR, parsing, redaction, redlining, and document diffing for legal files.

- [wraft/wraft](https://github.com/wraft/wraft) — Wraft is an open-source Document Lifecycle Management platform. · `Elix` `AGPL` 🟢 2026-10-03
- [moyupeng0422/legal-doc-redactor](https://github.com/moyupeng0422/legal-doc-redactor) — Fully offline legal document redaction tool: redact and restore, with no data ever leaving the machine. · `MIT` 🟢 2026-03-29
- [caipeijia833/doc-redaction](https://github.com/caipeijia833/doc-redaction) — Local-first offline document redaction and restoration for office documents, legal case files, images, audio and video. · `Jv` `Apache` 🟢 2026-10-03
- [jamietso/Tabular_Review](https://github.com/jamietso/Tabular_Review) — An AI-powered tabular review tool for legal professionals. · `TS` `MIT` 🟢 2026-01-27
- [OssamaLouati/Legal-AI_Project](https://github.com/OssamaLouati/Legal-AI_Project) — The Automated Legal Document Analysis Platform is a powerful web application that automates the laborious process of analyzing legal documents. · `TS` 🟢 2026-03-15
- [gandhiashutosh14/contract-clause-extraction](https://github.com/gandhiashutosh14/contract-clause-extraction) — Contract Clause Extraction: Audit & Inspection Rights · `MIT` 🟢 2026-09-17
- [AnjaneyaTripathi/knowledge_graph](https://github.com/AnjaneyaTripathi/knowledge_graph) — Knowledge Graph for Legal Documents using Litigation Releases from the SEC website. · `Nb` 🔴 2022-02-15

## Other Awesome Lists

Other legal open-source indexes — read these too.

- [ankane/awesome-legal](https://github.com/ankane/awesome-legal) — Awesome free legal document *templates* for companies (documents, not AI code — listed for reference). · `CC0-1.0` 🟢 2026-07-04
- [lawve-ai/awesome-legal-skills](https://github.com/lawve-ai/awesome-legal-skills) — A curated list of awesome Agent Skills for automating legal work · `Py` 🟢 2026-10-19
- [w95/awesome-claude-corporate-skills](https://github.com/w95/awesome-claude-corporate-skills) — 166 production-ready Claude AI skills organized by corporate role — executive leadership, finance, HR, marketing, sales, legal, operations, enginee… · `Py` `MIT` 🟢 2026-02-26
- [openlegaldata/awesome-legal-data](https://github.com/openlegaldata/awesome-legal-data) — A collection of datasets and other resources for legal text processing. · 🟢 2026-12-01
- [Vaquill-AI/awesome-legaltech](https://github.com/Vaquill-AI/awesome-legaltech) — A curated list of awesome LegalTech resources - open source platforms, AI models, MCP servers, companies, datasets, and tools for the global legal… · 🟢 2026-10-26
- [lilialla/awesome-legal-ai-zh](https://github.com/lilialla/awesome-legal-ai-zh) — One-stop map of open-source AI tools for Chinese lawyers and in-house counsel: 200+ GitHub-verified repos, grouped by work scenario, with commercia… · `Py` 🟢 2026-10-28
- [tanko-r/awesome-legal-tech](https://github.com/tanko-r/awesome-legal-tech) — A compilation of useful software, repos, and apps for lawyers and legal tech developers. · `HTML` 🟢 2026-12-07
- [chen-friedman/awesome-legaltech](https://github.com/chen-friedman/awesome-legaltech) — Curated open-source Legal AI & LegalTech — tools, datasets, benchmarks, and learning resources. Global scope; jurisdiction-tagged. · `CC0-1.0` 🟢 2026-04-06
- [apiotrowski-afk/awesome-legaltech-pl](https://github.com/apiotrowski-afk/awesome-legaltech-pl) — Prawo w kodzie — katalog polskich narzędzi, danych i modeli dla prawa. · `Py` `CC-BY-4.` 🟢 2026-11-27
- [ishandutta2007/Awesome-Legal](https://github.com/ishandutta2007/Awesome-Legal) — ⚖️👩🏻‍⚖️ Curated List of SaaS Products & Open-Source Projects Focused on AI Agents for Legal Workflows 🌟 Star if you like it! 🌟 · `MIT` 🟢 2026-11-07
- [hecongqing/Awesome-LLM4Law](https://github.com/hecongqing/Awesome-LLM4Law) — [Computer Science Review] A Survey of Large Language Models for Legal Tasks: Progress, Prospects and Challenges. · 🟢 2026-01-14
- [kingselyjoe/awesome-legal-dsh](https://github.com/kingselyjoe/awesome-legal-dsh) — Awesome list of legal projects and skills built natively on DeepSeek Harness, sorted by stars — a panoramic index of legal AI on DSH. · `MIT` 🟢 2026-08-17
- [matematicsolutions/awesome-matematic-skills-pl](https://github.com/matematicsolutions/awesome-matematic-skills-pl) — Polish hub of legal-AI skills - 45 skills in 8 Claude Code / Cowork bundles (LLM output verification, PL/EU case law, DOCX redline, audit bundle). · `Py` `MIT` 🟢 2026-11-20
- [rnckp/awesome-open-legal-switzerland](https://github.com/rnckp/awesome-open-legal-switzerland) — A curated list of open legal data sources, tools, and resources in Switzerland. · `Py` `CC0-1.0` 🟢 2026-11-28
- [simonpierreboucher02/awesome-llm-law](https://github.com/simonpierreboucher02/awesome-llm-law) — A curated awesome list of resources at the intersection of Large Language Models (LLMs) and the Legal Domain - Models, Datasets, Benchmarks, Tools,… · 🟢 2026-02-24
- [inhouseapac/awesome-in-house-legal](https://github.com/inhouseapac/awesome-in-house-legal) — A curated list of open-source projects that do real work for in-house legal teams. Maintained by IN-HOUSE APAC. · `CC0-1.0` 🟢 2026-06-11
- [gbrussich52/awesome-legal-mcp-servers](https://github.com/gbrussich52/awesome-legal-mcp-servers) — Curated list of AI tools & MCP servers for law firms — legal research, contract review, case management, billing, compliance. · 🟢 2026-11-23
- [HumblePaper/awesome-legal-ai-benchmarks](https://github.com/HumblePaper/awesome-legal-ai-benchmarks) — Awesome Legal AI Benchmarks · `CC0-1.0` 🟢 2026-11-06
- [maastrichtlawtech/awesome-legal-nlp](https://github.com/maastrichtlawtech/awesome-legal-nlp) — 📖 A curated list of LegalNLP resources from all around the web. · `MIT` 🟡 2025-10-14
- [pengxiao-song/awesome-chinese-legal-resources](https://github.com/pengxiao-song/awesome-chinese-legal-resources) — Curated collection of Chinese legal datasets and related resources. · 🔴 2023-06-20
- [dalinvip/Awesome-Law-NLP-Research-Work](https://github.com/dalinvip/Awesome-Law-NLP-Research-Work) — Awesome Law NLP Research Work, Paper, Competition, Onlline System · `Apache` 🔴 2023-03-20
- [CSHaitao/Awesome-LegalAI-Resources](https://github.com/CSHaitao/Awesome-LegalAI-Resources) — This repository aims to collect all LegalAI data to facilitate the development of intelligent justice systems · `MIT` 🔴 2023-07-15
- [officeanddragons/awesome-lawtech](https://github.com/officeanddragons/awesome-lawtech) — 😎 A community-curated list of awesome lawtech software and learning resources for legal technology and design. · `HTML` 🔴 2019-10-03
- [Liquid-Legal-Institute/Meta-Lex](https://github.com/Liquid-Legal-Institute/Meta-Lex) — A curated list to help all people who are interested in the transformation of the legal profession and industry, regardless of stage on their journ… · `CC-BY-SA` 🔴 2022-06-27
- [monk1337/awesome-legal-machine-learning](https://github.com/monk1337/awesome-legal-machine-learning) — A curated list of awesome legal machine learning algorithms,study materials,libraries and software (by language). · 🔴 2021-11-22

---

## Contributing

Found a legal AI repository that's missing, stale, or wrong? See [CONTRIBUTING.md](CONTRIBUTING.md).
Every entry must be a **code repository** — data portals, API docs, and product pages are out of scope.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/80x15.png)](https://creativecommons.org/publicdomain/zero/1.0/)

The list itself is CC0. Each linked project keeps its own license.
