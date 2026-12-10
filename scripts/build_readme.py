#!/usr/bin/env python3
"""Generate README.md (English) and README.zh.md (Chinese) from data/readme.json."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = json.loads((ROOT / "data/readme.json").read_text())

# Recompute status from pushed date to avoid stale hard-coded values
import datetime as _dt
_TODAY = _dt.date(2026, 12, 10)
def _months(p):
    if not p:
        return 999
    try:
        y, m, _ = map(int, p[:10].split("-"))
        return (_TODAY.year - y) * 12 + (_TODAY.month - m)
    except Exception:
        return 999
for _r in rows:
    if _r.get("status") == "🔴" and not _r.get("archived"):
        _m = _months(_r.get("pushed"))
        _r["status"] = "🟢" if _m <= 12 else ("🟡" if _m <= 24 else "🔴")

SECTIONS = [
    ("platform", "Full-stack Legal Platforms", "可自托管或开源的完整法律 AI 平台",
     "Self-hostable or open-source platforms you can run as a whole product.",
     "合同审查、法律研究、案件管理等一体化工作台，可整体部署。"),
    ("harness", "Legal Agent Frameworks & Orchestration", "法律 Agent 框架与编排",
     "Agent frameworks, multi-agent orchestration, and harnesses built for legal work.",
     "面向法律工作的 agent 框架、多 agent 编排与 harness。"),
    ("general", "General Agent Harnesses (legal-ready)", "通用 Agent Harness（可用于法律）",
     "General-purpose agent harnesses that legal projects are actually built on.",
     "法律项目实际基于的通用 agent harness。"),
    ("model", "Open-weight Legal Models", "开源法律模型",
     "Legal-domain and legal-adapted language models you can download and run.",
     "可下载运行的法律领域语言模型。"),
    ("data", "Data & Corpora (code only)", "数据与语料（仅代码）",
     "Repositories that ship the code to build a legal dataset — statute scrapers, court scrapers, corpus builders.",
     "提供构建法律数据集代码的仓库——法条爬虫、法院爬虫、语料构建。"),
    ("benchmark", "Benchmarks & Evaluation", "基准与评测",
     "Evaluation suites, benchmarks, and rubrics for legal AI.",
     "法律 AI 的评测集、基准与 rubric。"),
    ("mcp", "MCP Servers", "MCP 服务器",
     "Model Context Protocol servers exposing legal data and tools to any MCP-capable agent.",
     "把法律数据与工具暴露给任意支持 MCP 的 agent 的服务器。"),
    ("skills", "Agent Skills & Prompt Packs", "Agent 技能与提示词包",
     "Reusable SKILL.md / prompt packages encoding legal procedures.",
     "封装法律流程的可复用 SKILL.md / 提示词包。"),
    ("retrieval", "Retrieval & Citation Tooling", "检索与引证工具",
     "Citation parsing, verification, legal search, and RAG infrastructure.",
     "引证解析、核验、法律检索与 RAG 基础设施。"),
    ("docproc", "Document Processing", "文档处理",
     "OCR, parsing, redaction, redlining, and document diffing for legal files.",
     "法律文件的 OCR、解析、脱敏、红线与版本比对。"),
    ("awesome", "Other Awesome Lists", "其他 Awesome 列表",
     "Other legal open-source indexes — read these too.",
     "其他法律开源索引——也值得看。"),
]

def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()

def md_line(r, zh=False):
    # status may already include a date ("🟢 2026-10"); only append pushed when it is bare
    st = r["status"]
    if len(st) <= 3:  # emoji only -> append date
        st = f"{st} {r['pushed'] or '?'}"
    meta = " ".join(x for x in [f"`{r['lang']}`" if r["lang"] else "",
                                 f"`{r['lic']}`" if r["lic"] else "",
                                 st] if x)
    # Chinese edition prefers desc_zh
    d = esc(r.get("desc_zh") if zh and r.get("desc_zh") else r.get("desc")) or ("—")
    limit = 110 if zh else 150   # CJK is denser; use a shorter cutoff
    if len(d) > limit:
        d = d[:limit - 3].rstrip() + "…"
    return f"- [{r['full']}]({r['url']}) — {d} · {meta}"

HEADER_EN = """# Legal AI Hub

**English** · [中文版](README.zh.md) · [Contributing](CONTRIBUTING.md)

![Updated](https://img.shields.io/badge/updated-2026--12-brightgreen)

> **A survey of the open-source legal AI landscape — what exists, what it does, and where the ecosystem is going.**

Open-source projects related to legal work — from the infrastructure layer to end-user products:

{CATLIST_EN}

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
"""

HEADER_ZH = """# 法律 AI Hub

[English](README.md) · **中文版** · [贡献指南](CONTRIBUTING.md)

![Updated](https://img.shields.io/badge/updated-2026--12-brightgreen)

> **一份法律 AI 开源生态的观察——都有什么、各自做什么、这个领域在往哪走。**

收录**与法律工作相关的开源项目**，从底层基础设施到面向终端用户的产品：

{CATLIST_ZH}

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
"""

def build(zh=False):
    # Both the intro list and the TOC derive from SECTIONS, so names and order always match
    blurb = {
        "platform": ("Full-stack platforms — self-hostable legal AI you can run as a whole product",
                     "全栈平台 —— 可自托管、能整体跑起来的法律 AI 产品"),
        "harness": ("Agent frameworks — multi-agent orchestration and harnesses for legal work",
                    "Agent 框架 —— 面向法律工作的多 agent 编排与 harness"),
        "mcp": ("MCP servers — connect official legal data to any MCP-capable agent",
                "MCP 服务器 —— 把官方法律数据接入任意支持 MCP 的 agent"),
        "skills": ("Agent skills — reusable procedures and prompt packs for legal tasks",
                   "Agent 技能 —— 可复用的法律任务流程与提示词包"),
        "model": ("Open-weight models — legal and legal-adapted LLMs you can download and run",
                  "开源模型 —— 可下载运行的法律领域语言模型"),
        "data": ("Data & corpora — statute scrapers, court scrapers, corpus builders",
                 "数据与语料 —— 法条爬虫、法院爬虫、语料构建"),
        "retrieval": ("Retrieval & citation tooling — citation parsing, verification, legal search",
                      "检索与引证工具 —— 引证解析、核验、法律检索"),
        "docproc": ("Document processing — OCR, redaction, redlining, diffing for legal files",
                    "文档处理 —— 法律文件的 OCR、脱敏、红线、比对"),
        "benchmark": ("Benchmarks — evaluation suites and rubrics for legal AI",
                      "评测基准 —— 法律 AI 的评测集与 rubric"),
        "awesome": ("Other lists — related indexes worth reading",
                    "其他索引 —— 值得一看的相关清单"),
        "general": ("General agent harnesses — coding/agent harnesses legal projects are built on",
                    "通用 Harness —— 法律项目实际基于的通用 agent harness"),
    }
    lines = []
    for k, en, cn, den, dcn in SECTIONS:
        if not any(r["cat"] == k for r in rows):
            continue
        name = cn if zh else en
        desc = dcn if zh else den
        if zh:
            lines.append(f"- **{name}**：{desc}") if name not in desc else lines.append(f"- **{name}**")
        else:
            lines.append(f"- **{name}** — {desc}")
    catlist = "\n".join(lines)
    h = (HEADER_ZH if zh else HEADER_EN).replace("{CATLIST_ZH}" if zh else "{CATLIST_EN}", catlist)
    out = [h]
    # TOC
    toc = ["## Contents\n"] if not zh else ["## 目录\n"]
    for key, en, cn, _, _ in SECTIONS:
        n = len([r for r in rows if r["cat"] == key])
        if n == 0:
            continue
        title = cn if zh else en
        anchor = title.lower().replace(" ", "-")
        anchor = re.sub(r'[^\w\-一-鿿]', '', anchor)
        toc.append(f"- [{title}](#{anchor})")
    out.append("\n".join(toc) + "\n---\n")

    for key, en, cn, den, dcn in SECTIONS:
        items = [r for r in rows if r["cat"] == key]
        if not items:
            continue
        # Sort by maintenance status (active -> stale -> archived), then by stars descending;
        # an optional 'rank' overrides stars as the ordering key (higher rank = earlier)
        STATUS_RANK = {"🟢": 0, "🟡": 1, "🔴": 2}
        def _rank(r):
            st = (r.get("status") or "")[:1]
            return STATUS_RANK.get(st, 3)
        def _order(r):
            # 'rank' acts as a virtual star count: larger value sorts earlier
            return r.get("rank", r["stars"])
        items.sort(key=lambda x: (_rank(x), -_order(x), x["full"].lower()))
        title = cn if zh else en
        desc = dcn if zh else den
        out.append(f"## {title}\n\n{desc}\n")
        for r in items:
            out.append(md_line(r, zh))
        out.append("")
    # footer
    out.append("""---

## Contributing

Found a legal AI repository that's missing, stale, or wrong? See [CONTRIBUTING.md](CONTRIBUTING.md).
Every entry must be a **code repository** — data portals, API docs, and product pages are out of scope.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/80x15.png)](https://creativecommons.org/publicdomain/zero/1.0/)

The list itself is CC0. Each linked project keeps its own license.
""" if not zh else """---

## 贡献

发现遗漏、停更或标错的法律 AI 仓库？见 [CONTRIBUTING.md](CONTRIBUTING.md)。
每条都必须是**代码仓库**——数据门户、API 文档和产品官网不在收录范围。

## 许可

[![CC0](https://licensebuttons.net/p/zero/1.0/80x15.png)](https://creativecommons.org/publicdomain/zero/1.0/)

列表本身 CC0，各链接项目保留各自许可证。
""")
    return "\n".join(out)

(ROOT / "README.md").write_text(build(False).replace("\n\n\n", "\n\n"), encoding="utf-8")
(ROOT / "README.zh.md").write_text(build(True).replace("\n\n\n", "\n\n"), encoding="utf-8")
print(f"README.md {len((ROOT/'README.md').read_text())} 字符")
print(f"README.zh.md {len((ROOT/'README.zh.md').read_text())} 字符")
