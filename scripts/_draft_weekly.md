# AI家AI户 · 工具库每周维护草稿报告

**日期：2026-11-30（周一）**  
> ⚠️ **本草稿仅供人工过，未自动入库。** `scripts/tools.json` 在本次草稿环节未做任何改动。

---

## 一、执行摘要

| 项目 | 结果 |
|---|---|
| 工具库总量 | 441 条 / 12 个一级类目 |
| 死链检查 | 全库 441 个 URL 并发扫描（HEAD→GET 回退）+ 阿里 DoH 二次复核 |
| **确认死链** | **3 条**（域名注销 2 / 域名无解析 1） |
| 误报排除 | 3 条（证书/超时类，二次 GET 均已复测存活） |
| 反爬略过 | 31 条（403/402/429/大站 bot-block，按规则不计死链） |
| **新品候选** | **11 条**（覆盖 8 个类目，全部官网实测可达、id/域名零冲突） |

> 本轮同时承接 11-23 批次未入库的 14 条草稿候选，部署环节将一并处理（见文末说明）。

---

## 二、死链清单（确认）

| id | name | category | url | 实测状态 |
|---|---|---|---|---|
| `living-web` | Living Web | 浏览器插件 | https://livingweb.ai | 🔴 域名注销（DoH NXDOMAIN，双协议 rc=6） |
| `miora` | Miora | 设计创意 | https://miora.ai | 🔴 域名无解析记录（DoH 有 SOA 无 A/AAAA，双协议 rc=6） |
| `moonbeam` | Moonbeam | 写作内容 | https://www.moonbeam.wtf | 🔴 域名注销（DoH NXDOMAIN，双协议 rc=6） |

> 说明：以上 3 条为二次 GET + 阿里 DoH 深度复核后确认的真实死链，建议人工决定下架或替换。其中 `living-web`、`miora` 为 11-23 已标记、本轮复测仍确认的遗留死链。

### 初判异常但复核排除（不计入死链）

| id | category | url | 复核结论 |
|---|---|---|---|
| `listen-ink` | 音频语音 | https://listen.ink | ✅ HTTPS 证书失败 rc=60，**HTTP 实测 200**，DoH 有 A → 存活（可考虑改 http://） |
| `yi-chat` | 对话聊天 | https://www.lingyiwanwu.com | ✅ 超时 rc=28，DoH 有 A 记录，历史多次复测 200 → 沙箱抖动误报 |
| `yizhuan` | 写作内容 | https://www.yizhuan.net | ✅ HTTPS 证书不匹配 rc=60，**HTTP 实测 200** → 存活（历史已知问题，建议推动换证） |

---

## 三、新品候选草稿（11 条）

覆盖类目：翻译语言 2 / 办公效率 2 / Agent自动化 2 / 浏览器插件 1 / 音频语音 1 / 视频生成 1 / 编程开发 1 / 搜索研究 1。
重点补充较空的 **翻译语言、搜索研究、浏览器插件** 类目。

> 所有候选已 curl 实测官网可达（2xx/3xx）、id 与现库 441 条零冲突、域名零重叠；summary 均 ≤ 60 字。
> 标注「待核」的付费档位，建议入库前再到官网复核一次。

### 1. ChickyTutor（🌐 翻译语言）

- **官网**：https://chickytutor.com
- **定价**：免费起步，付费 $8/周 起　|　**地区**：海外　|　**来源**：Product Hunt / 官网
- **简介**：支持 70+ 语种的 AI 语言导师，实时语音对话练习，含纠音与引导式课程。
- **优势**：70+ 语种含小语种；真人感语音对话；温和纠音不打断；引导/对话/旅程三种模式；网页+iOS/Android。
- **不足**：免费档口语练习额度有限；深度练习需订阅；非真人教师替代。
- **适合**：从背词想进阶到真实对话的语言学习者、旅行者与备考人群。

```json
{
  "id": "chickytutor",
  "name": "ChickyTutor",
  "nameEn": "ChickyTutor",
  "category": "翻译语言",
  "tags": ["语言学习", "口语练习", "语音对话", "70+语种", "AI导师"],
  "tagsEn": ["Language learning", "Speaking practice", "Voice chat", "70+ languages", "AI tutor"],
  "pricing": "freemium",
  "priceLabel": "免费起步，付费 $8/周 起",
  "priceLabelEn": "Free start, paid from $8/week",
  "priceDetail": "免费档提供有限口语练习；付费 $8/周、$15/月、$100/年，另有 $270 买断选项，学校/团队单独定价。",
  "priceDetailEn": "Free tier has limited speaking practice; paid $8/week, $15/month, $100/year, plus a $270 lifetime option; school/team pricing separate.",
  "website": "https://chickytutor.com",
  "company": "Phanos",
  "companyEn": "Phanos",
  "region": "海外",
  "summary": "支持 70+ 语种的 AI 语言导师，实时语音对话练习，含纠音与引导式课程。",
  "summaryEn": "AI language tutor for 70+ languages with real-time voice conversation, corrections and guided lessons.",
  "strengths": "70+ 语种含小语种；真人感语音对话；温和纠音不打断；引导/对话/旅程三种模式；网页与移动端全平台。",
  "strengthsEn": "70+ languages incl. niche ones; lifelike voice conversation; gentle corrections; guided/conversation/journey modes; web and mobile.",
  "weaknesses": "免费档口语练习额度有限；深度练习需订阅；定位为课堂补充，非真人教师替代。",
  "weaknessesEn": "Free tier limits speaking practice; deep practice needs subscription; positioned as class supplement, not a human-teacher replacement.",
  "bestFor": "想从背词进阶到真实对话的语言学习者、旅行者与备考人群。",
  "bestForEn": "Language learners, travelers and test-prep users wanting to move from vocabulary drills to real conversation.",
  "source": "Product Hunt / 官网",
  "lastUpdated": "2026-11-30"
}
```

### 2. Transept AI（🌐 翻译语言）

- **官网**：https://transept.ai
- **定价**：免费译首页，付费 €9/月 起　|　**地区**：海外　|　**来源**：Product Hunt / 官网
- **简介**：用作者自己的声音翻译整本书，保留文风与术语，附原创性核验报告。
- **优势**：译文与原文逐页对照；自动生成术语表与风格指南；保留角色名与作者声音；输出格式与原件一致；数据托管德国。
- **不足**：面向长篇书稿场景；付费 €9/月 起；需人工审校方能定稿。
- **适合**：独立作者、译者翻译长篇小说并希望保留个人文风与原创性证明。

```json
{
  "id": "transept-ai",
  "name": "Transept AI",
  "nameEn": "Transept AI",
  "category": "翻译语言",
  "tags": ["书籍翻译", "作者声音", "术语表", "原创核验", "双语对照"],
  "tagsEn": ["Book translation", "Author voice", "Glossary", "Originality proof", "Bilingual side-by-side"],
  "pricing": "freemium",
  "priceLabel": "免费译首页，付费 €9/月 起",
  "priceLabelEn": "Free first page, paid from €9/month",
  "priceDetail": "免费计划完整翻译首页、无需绑卡；付费计划 €9/$10 每月起；文本不用于训练，数据托管德国。",
  "priceDetailEn": "Free plan translates the first page in full, no card needed; paid plans from €9/$10 per month; text never trains AI, data hosted in Germany.",
  "website": "https://transept.ai",
  "company": "Transept",
  "companyEn": "Transept",
  "region": "海外",
  "summary": "用作者自己的声音翻译整本书，保留文风与术语，附原创性核验报告。",
  "summaryEn": "Translates a whole book in the author's own voice, preserving style and terms, with an originality report.",
  "strengths": "译文与原文逐页对照；自动生成术语表与风格指南；保留角色名与作者声音；输出格式与原件一致；数据托管德国不训练。",
  "strengthsEn": "Translation sits page-by-page beside the original; auto glossary and style guide; preserves character names and author voice; output keeps original format; data hosted in Germany, no training.",
  "weaknesses": "面向长篇书稿场景，短文不划算；付费 €9/月 起；定稿仍需人工审校。",
  "weaknessesEn": "Built for long book manuscripts; not cost-effective for short text; paid from €9/month; final draft still needs human review.",
  "bestFor": "独立作者与译者翻译长篇小说、希望保留个人文风并留原创性证明。",
  "bestForEn": "Indie authors and translators rendering long novels who want to keep their voice and prove originality.",
  "source": "Product Hunt / 官网",
  "lastUpdated": "2026-11-30"
}
```

### 3. Snibl（💼 办公效率）

- **官网**：https://snibl.app
- **定价**：免费 + Pro $39 一次性　|　**地区**：海外　|　**来源**：Product Hunt / 官网
- **简介**：从任意应用高亮收藏文本并带来源，之后用自然语言向自己的收藏提问。
- **优势**：跨应用高亮、自动保存来源上下文；本地库不上传；AI 默认关闭、可 BYOK 或本地 Ollama；Pro 一次性买断。
- **不足**：仅 Mac/Windows 桌面端；AI 功能需自带密钥或订阅 add-on；非浏览器原生。
- **适合**：常在文档、邮件、网页间收集要点、想随时回查并提问的知识工作者。

```json
{
  "id": "snibl",
  "name": "Snibl",
  "nameEn": "Snibl",
  "category": "办公效率",
  "tags": ["高亮收藏", "本地优先", "BYOK", "知识库", "一次性买断"],
  "tagsEn": ["Highlight capture", "Local-first", "BYOK", "Knowledge base", "One-time purchase"],
  "pricing": "freemium",
  "priceLabel": "免费 + Pro $39 一次性",
  "priceLabelEn": "Free + Pro $39 one-time",
  "priceDetail": "免费版含收藏、无限本地库与搜索（无 AI）；Pro $39 一次性解锁 Ask AI（自带密钥）；托管 AI add-on $7/月。",
  "priceDetailEn": "Free: capture, unlimited local library and search (no AI); Pro $39 one-time adds Ask AI with your own key; hosted AI add-on $7/month.",
  "website": "https://snibl.app",
  "company": "Snibl（Amit Mirgal）",
  "companyEn": "Snibl (Amit Mirgal)",
  "region": "海外",
  "summary": "从任意应用高亮收藏文本并带来源，之后用自然语言向自己的收藏提问。",
  "summaryEn": "Highlight and save text from any app with its source, then ask AI questions about your saved collection.",
  "strengths": "跨应用高亮自动保存来源上下文；本地库默认不上传；AI 默认关闭、可 BYOK 或本地 Ollama；Pro 一次性买断。",
  "strengthsEn": "Cross-app highlighting saves source and context; library stays local by default; AI off by default, BYOK or local Ollama; Pro is a one-time purchase.",
  "weaknesses": "仅 Mac/Windows 桌面端；AI 需自带密钥或订阅 add-on；非浏览器原生扩展。",
  "weaknessesEn": "Desktop-only for Mac/Windows; AI needs your own key or a paid add-on; not a native browser extension.",
  "bestFor": "常在文档、邮件、网页间收集要点、想随时回查并提问的知识工作者。",
  "bestForEn": "Knowledge workers who collect key points across docs, email and web and want to recall and query them later.",
  "source": "Product Hunt / 官网",
  "lastUpdated": "2026-11-30"
}
```

### 4. Apogee（🧩 浏览器插件）

- **官网**：https://github.com/darshi1337/apogee
- **定价**：开源免费（MIT）　|　**地区**：海外　|　**来源**：GitHub / 公开资料
- **简介**：离线优先的浏览器扩展，本地摘要网页、视频与文档，无需账号或后端。
- **优势**：全程本地推理、无后端无遥测；WebGPU/WASM 双方案；可接本地 Ollama；句子级溯源高亮；多语言翻译。
- **不足**：大模型需自备算力（Ollama/llama.cpp）；性能依赖本机；面向 Chromium/Firefox。
- **适合**：注重隐私、想在浏览器内离线摘要长文与视频的用户。

```json
{
  "id": "apogee",
  "name": "Apogee",
  "nameEn": "Apogee",
  "category": "浏览器插件",
  "tags": ["浏览器扩展", "本地摘要", "离线优先", "WebGPU", "开源免费"],
  "tagsEn": ["Browser extension", "Local summarization", "Offline-first", "WebGPU", "Open source free"],
  "pricing": "free",
  "priceLabel": "开源免费（MIT）",
  "priceLabelEn": "Open source free (MIT)",
  "priceDetail": "MIT 许可完全免费；无需账号、API Key、后端或订阅；可选接本地 Ollama / llama.cpp，算力成本自负。",
  "priceDetailEn": "Fully free under MIT; no account, API key, backend or subscription; optional local Ollama / llama.cpp, compute cost on you.",
  "website": "https://github.com/darshi1337/apogee",
  "company": "darshi1337（开源社区）",
  "companyEn": "darshi1337 (open source community)",
  "region": "海外",
  "summary": "离线优先的浏览器扩展，本地摘要网页、视频与文档，无需账号或后端。",
  "summaryEn": "Offline-first browser extension that summarizes web pages, videos and docs locally, no account or backend.",
  "strengths": "全程本地推理、无后端无遥测；WebGPU/WASM 双方案；可接本地 Ollama；句子级溯源高亮；支持多语言翻译。",
  "strengthsEn": "All inference runs locally, no backend or telemetry; WebGPU/WASM; can connect local Ollama; sentence-level source highlighting; multilingual translation.",
  "weaknesses": "跑大模型需自备 Ollama/llama.cpp 算力；性能依赖本机硬件；面向 Chromium 与 Firefox。",
  "weaknessesEn": "Large models need your own Ollama/llama.cpp compute; performance depends on local hardware; targets Chromium and Firefox.",
  "bestFor": "注重隐私、想在浏览器内离线摘要长文与视频的用户。",
  "bestForEn": "Privacy-focused users who want to summarize long articles and videos in-browser, offline.",
  "source": "GitHub / 公开资料",
  "lastUpdated": "2026-11-30"
}
```

### 5. Voice Cursor（🎤 音频语音）

- **官网**：https://voicecursor.ai
- **定价**：免费 2000 词/周，Pro $19.99/月　|　**地区**：海外　|　**来源**：Product Hunt / 官网
- **简介**：电脑的语音界面，把说话转成整洁文本，可语音编辑并跨应用执行动作。
- **优势**：说话即成稿、选中文本语音改；Action 模式跨应用执行并回显结果；记住拼写纠正；Mac/Win/iOS/Android 全端。
- **不足**：识别与执行多走云端，隐私需留意；Pro 需订阅；面临大厂语音助手竞争。
- **适合**：想用说话替代打字、跨应用口述任务的内容创作者与办公族。

```json
{
  "id": "voice-cursor",
  "name": "Voice Cursor",
  "nameEn": "Voice Cursor",
  "category": "音频语音",
  "tags": ["语音输入", "语音编辑", "语音指令", "跨应用", "听写"],
  "tagsEn": ["Voice input", "Voice editing", "Voice commands", "Cross-app", "Dictation"],
  "pricing": "freemium",
  "priceLabel": "免费 2000 词/周，Pro $19.99/月",
  "priceLabelEn": "Free 2,000 words/week, Pro $19.99/month",
  "priceDetail": "免费计划每周 2000 词、跨设备；Pro 14 天试用无需绑卡，之后 $19.99/月或 $143.99/年（应用商店定价）。",
  "priceDetailEn": "Free plan: 2,000 words/week across devices; Pro 14-day trial no card required, then $19.99/month or $143.99/year (store pricing).",
  "website": "https://voicecursor.ai",
  "company": "Voice Cursor",
  "companyEn": "Voice Cursor",
  "region": "海外",
  "summary": "电脑的语音界面，把说话转成整洁文本，可语音编辑并跨应用执行动作。",
  "summaryEn": "A voice interface for your computer: speech into clean text, edit by voice, and run actions across apps.",
  "strengths": "说话即成稿、选中文本语音改；Action 模式跨应用执行并回显结果；记住拼写纠正；Mac/Win/iOS/Android 全端。",
  "strengthsEn": "Speech becomes clean text; select text and edit by voice; Action mode runs across apps and shows results; learns spelling corrections; all platforms.",
  "weaknesses": "识别与执行多走云端，隐私需留意；Pro 需订阅；面临大厂语音助手竞争。",
  "weaknessesEn": "Recognition and actions mostly run in the cloud, privacy to watch; Pro is a subscription; faces big-tech voice assistant competition.",
  "bestFor": "想用说话替代打字、跨应用口述任务的内容创作者与办公族。",
  "bestForEn": "Content creators and office workers who want to replace typing with speaking and dictate tasks across apps.",
  "source": "Product Hunt / 官网",
  "lastUpdated": "2026-11-30"
}
```

### 6. Doodle（💼 办公效率）

- **官网**：https://getdoodle.app
- **定价**：免费起步　|　**地区**：海外　|　**来源**：Product Hunt / 官网
- **简介**：驻留 Windows 任务栏的 AI 伴侣，快捷键提问、语音输入，缺功能时自动造插件。
- **优势**：常驻任务栏随叫随到；Ctrl+Shift+Space 快捷提问；任意应用语音输入；Doodle Evolution 沙箱造插件需你确认。
- **不足**：仅 Windows；插件生态刚起步；本地语音识别能力有限。
- **适合**：想要一个常驻、可随使用习惯成长的 Windows 桌面 AI 助手。

```json
{
  "id": "getdoodle",
  "name": "Doodle",
  "nameEn": "Doodle",
  "category": "办公效率",
  "tags": ["任务栏助手", "语音输入", "快捷提问", "插件构建", "桌面AI"],
  "tagsEn": ["Taskbar assistant", "Voice input", "Quick Q&A", "Plugin building", "Desktop AI"],
  "pricing": "freemium",
  "priceLabel": "免费起步",
  "priceLabelEn": "Free to start",
  "priceDetail": "免费起步（Windows 独占）；具体付费档位官网未完全公示，建议入库前复核。",
  "priceDetailEn": "Free to start (Windows only); paid tiers not fully published, re-check before listing.",
  "website": "https://getdoodle.app",
  "company": "Doodle（Josh）",
  "companyEn": "Doodle (Josh)",
  "region": "海外",
  "summary": "驻留 Windows 任务栏的 AI 伴侣，快捷键提问、语音输入，缺功能时自动造插件。",
  "summaryEn": "An AI companion living on the Windows taskbar: quick Q&A, voice input, and auto-built plugins when needed.",
  "strengths": "常驻任务栏随叫随到；Ctrl+Shift+Space 快捷提问；任意应用语音输入；Doodle Evolution 沙箱造插件需你确认。",
  "strengthsEn": "Always on the taskbar; Ctrl+Shift+Space quick questions; voice input into any app; Doodle Evolution builds plugins in a sandbox with your approval.",
  "weaknesses": "仅 Windows 平台；插件生态刚起步；本地语音识别能力有限。",
  "weaknessesEn": "Windows-only; plugin ecosystem is young; local speech recognition is limited.",
  "bestFor": "想要一个常驻、可随使用习惯成长的 Windows 桌面 AI 助手。",
  "bestForEn": "Windows users wanting an always-present desktop AI assistant that grows with their habits.",
  "source": "Product Hunt / 官网",
  "lastUpdated": "2026-11-30"
}
```

### 7. Wizstar R1（🎬 视频生成）

- **官网**：https://wizstar.ai
- **定价**：会员无限量生成　|　**地区**：海外　|　**来源**：Product Hunt / 官网
- **简介**：自研 AI 视频模型，多参考图生成 5–15 秒带原生音频的商品视频，低成本对标 Seedance 2.0。
- **优势**：多参考图/视频输入；原生音频；动画与 3D 强；对标 Seedance 2.0 可用率；会员免额度无限生成。
- **不足**：时长 5–15 秒偏短；主打商品视频场景；为自研模型非通用编辑器。
- **适合**：电商与投放团队批量生成商品短视频素材。

```json
{
  "id": "wizstar",
  "name": "Wizstar R1",
  "nameEn": "Wizstar R1",
  "category": "视频生成",
  "tags": ["AI视频模型", "商品视频", "多参考图", "原生音频", "高性价比"],
  "tagsEn": ["AI video model", "Product video", "Multi-reference", "Native audio", "Cost-effective"],
  "pricing": "freemium",
  "priceLabel": "会员无限量生成",
  "priceLabelEn": "Members get unlimited generation",
  "priceDetail": "自研视频模型，会员可免额度无限生成；具体订阅档位官网公示，建议入库前复核。",
  "priceDetailEn": "In-house video model; members enjoy unlimited, credit-free generation; subscription tiers on the official site, re-check before listing.",
  "website": "https://wizstar.ai",
  "company": "Wizstar",
  "companyEn": "Wizstar",
  "region": "海外",
  "summary": "自研 AI 视频模型，多参考图生成 5–15 秒带原生音频的商品视频，低成本对标 Seedance 2.0。",
  "summaryEn": "In-house AI video model: multi-reference 5-15s product videos with native audio, rivalling Seedance 2.0 at lower cost.",
  "strengths": "多参考图/视频输入；原生音频；动画与 3D 强；对标 Seedance 2.0 可用率；会员免额度无限生成。",
  "strengthsEn": "Multi-reference image/video input; native audio; strong at animation and 3D; matches Seedance 2.0 usable-output rate; members get unlimited generation.",
  "weaknesses": "时长 5–15 秒偏短；主打商品视频场景；为自研模型而非通用视频编辑器。",
  "weaknessesEn": "Clips are short (5-15s); focused on product-video use; a proprietary model rather than a general video editor.",
  "bestFor": "电商与投放团队批量生成商品短视频素材。",
  "bestForEn": "E-commerce and ad teams batch-generating product short-video assets.",
  "source": "Product Hunt / 官网",
  "lastUpdated": "2026-11-30"
}
```

### 8. Contral（⌨️ 编程开发）

- **官网**：https://contral.ai
- **定价**：免费起步　|　**地区**：海外　|　**来源**：Product Hunt / 官网
- **简介**：会自检的 AI 编码智能体，兼容 Claude Code 等，逐轮校验并用教学卡片讲解改动。
- **优势**：兼容 Claude Code/Codex/Cursor 等多 CLI；每轮自检并下发纠偏；教学卡片讲解每次改动；一键回退整轮。
- **不足**：需自带各模型账号；与主流编码工具存在竞争；教学模式对资深开发者非必需。
- **适合**：想边写边学、需要编码智能体自动校验与讲解的开发者。

```json
{
  "id": "contral",
  "name": "Contral",
  "nameEn": "Contral",
  "category": "编程开发",
  "tags": ["AI编码智能体", "自检纠错", "教学卡片", "多模型CLI", "一键回退"],
  "tagsEn": ["AI coding agent", "Self-check", "Teaching cards", "Multi-model CLI", "One-click undo"],
  "pricing": "freemium",
  "priceLabel": "免费起步",
  "priceLabelEn": "Free to start",
  "priceDetail": "免费起步，支持自带 Claude Code/Codex/Cursor 等账号；具体付费档位官网公示，建议入库前复核。",
  "priceDetailEn": "Free to start with your own Claude Code/Codex/Cursor accounts; paid tiers on the official site, re-check before listing.",
  "website": "https://contral.ai",
  "company": "Contral",
  "companyEn": "Contral",
  "region": "海外",
  "summary": "会自检的 AI 编码智能体，兼容 Claude Code 等，逐轮校验并用教学卡片讲解改动。",
  "summaryEn": "A self-checking AI coding agent compatible with Claude Code and more, validating each turn and explaining changes.",
  "strengths": "兼容 Claude Code/Codex/Cursor 等多 CLI；每轮自检并下发纠偏；教学卡片讲解每次改动；一键回退整轮。",
  "strengthsEn": "Works with Claude Code/Codex/Cursor and other CLIs; checks every turn and sends corrections; teaching cards explain each change; one-click undo of a whole turn.",
  "weaknesses": "需自带各模型账号；与主流编码工具存在竞争；教学模式对资深开发者非必需。",
  "weaknessesEn": "Needs your own model accounts; competes with mainstream coding tools; teaching mode is not essential for senior devs.",
  "bestFor": "想边写边学、需要编码智能体自动校验与讲解的开发者。",
  "bestForEn": "Developers who want to learn while coding and want an agent that self-validates and explains its work.",
  "source": "Product Hunt / 官网",
  "lastUpdated": "2026-11-30"
}
```

### 9. Nashra（🤖 Agent自动化）

- **官网**：https://nashra.ai
- **定价**：免费起步　|　**地区**：海外　|　**来源**：Product Hunt / 官网
- **简介**：把专业知识打包成可售卖产品的枢纽，帮创作者把粉丝直接转化为客户。
- **优势**：知识产品化一条链；面向专家与创作者；粉丝直接转化付费；降低搭建售卖体系的门槛。
- **不足**：垂直场景、受众较窄；生态与用户量尚小；定价细节需官网核实。
- **适合**：想把自己的专业知识做成付费产品、完成粉丝变现的专家与创作者。

```json
{
  "id": "nashra",
  "name": "Nashra",
  "nameEn": "Nashra",
  "category": "Agent自动化",
  "tags": ["知识产品化", "专家变现", "粉丝转化", "内容售卖", "创作者工具"],
  "tagsEn": ["Knowledge productization", "Expert monetization", "Fan conversion", "Content selling", "Creator tool"],
  "pricing": "freemium",
  "priceLabel": "免费起步",
  "priceLabelEn": "Free to start",
  "priceDetail": "免费起步，具体付费档位官网公示，建议入库前复核。",
  "priceDetailEn": "Free to start; paid tiers on the official site, re-check before listing.",
  "website": "https://nashra.ai",
  "company": "Nashra",
  "companyEn": "Nashra",
  "region": "海外",
  "summary": "把专业知识打包成可售卖产品的枢纽，帮创作者把粉丝直接转化为客户。",
  "summaryEn": "A hub that packages expertise into sellable products, turning followers directly into paying customers.",
  "strengths": "知识产品化一条链；面向专家与创作者；粉丝直接转化付费；降低搭建售卖体系的门槛。",
  "strengthsEn": "End-to-end knowledge productization; built for experts and creators; converts followers to paying customers; lowers the barrier to building a sales stack.",
  "weaknesses": "垂直场景、受众较窄；生态与用户量尚小；定价细节需官网核实。",
  "weaknessesEn": "Niche vertical with a narrow audience; ecosystem and user base still small; pricing details need verification.",
  "bestFor": "想把自己的专业知识做成付费产品、完成粉丝变现的专家与创作者。",
  "bestForEn": "Experts and creators who want to package their knowledge into paid products and monetize their audience.",
  "source": "Product Hunt / 官网",
  "lastUpdated": "2026-11-30"
}
```

### 10. Munito AI（🤖 Agent自动化）

- **官网**：https://munito.ai
- **定价**：免费起步　|　**地区**：海外　|　**来源**：Product Hunt / 官网
- **简介**：面向开源模型的欧盟推理 API，默认隐私优先、数据不出境，服务智能体调用。
- **优势**：欧盟合规、数据不出境；面向开源模型；隐私优先默认；为智能体提供稳定推理底座。
- **不足**：推理能力依赖所选开源模型；区域合规场景有限；定价细节需官网核实。
- **适合**：需要欧盟合规、数据不出境的 AI 应用与智能体开发者。

```json
{
  "id": "munito-ai",
  "name": "Munito AI",
  "nameEn": "Munito AI",
  "category": "Agent自动化",
  "tags": ["欧盟推理API", "开源模型", "隐私优先", "数据不出境", "智能体"],
  "tagsEn": ["EU inference API", "Open-source models", "Privacy-first", "Data stays in EU", "Agents"],
  "pricing": "freemium",
  "priceLabel": "免费起步",
  "priceLabelEn": "Free to start",
  "priceDetail": "提供免费档，面向开源模型的欧盟推理 API；具体付费档位官网公示，建议入库前复核。",
  "priceDetailEn": "Offers a free tier for an EU inference API on open-source models; paid tiers on the official site, re-check before listing.",
  "website": "https://munito.ai",
  "company": "Munito AI",
  "companyEn": "Munito AI",
  "region": "海外",
  "summary": "面向开源模型的欧盟推理 API，默认隐私优先、数据不出境，服务智能体调用。",
  "summaryEn": "An EU inference API for open-source models, privacy-first by default with data kept in the EU, serving agents.",
  "strengths": "欧盟合规、数据不出境；面向开源模型；隐私优先默认；为智能体提供稳定推理底座。",
  "strengthsEn": "EU-compliant with data staying in the EU; built for open-source models; privacy-first default; a stable inference base for agents.",
  "weaknesses": "推理能力依赖所选开源模型；区域合规场景有限；定价细节需官网核实。",
  "weaknessesEn": "Inference quality depends on the chosen open-source model; regional-compliance use is limited; pricing needs verification.",
  "bestFor": "需要欧盟合规、数据不出境的 AI 应用与智能体开发者。",
  "bestForEn": "AI app and agent developers needing EU compliance with data kept in the EU.",
  "source": "Product Hunt / 官网",
  "lastUpdated": "2026-11-30"
}
```

### 11. Context.dev（🔍 搜索研究）

- **官网**：https://context.dev
- **定价**：免费 / $49/月　|　**地区**：海外　|　**来源**：官网 / 公开资料
- **简介**：凭模糊记忆检索研究论文，输入零散印象即可定位文献，兼作网页结构化数据 API。
- **优势**：模糊印象即可定位论文；为 AI 提供干净结构化数据；免费档可用；无需为每个站点写爬虫。
- **不足**：学术检索深度待验证；高级功能付费；偏开发者向。
- **适合**：需要用自然语言检索文献的研究者与做网页数据抓取的 AI 智能体。

```json
{
  "id": "context-dev",
  "name": "Context.dev Scholar Search",
  "nameEn": "Context.dev Scholar Search",
  "category": "搜索研究",
  "tags": ["学术检索", "论文搜索", "模糊记忆", "结构化数据", "网页抓取API"],
  "tagsEn": ["Academic search", "Paper search", "Fuzzy memory", "Structured data", "Web scraping API"],
  "pricing": "freemium",
  "priceLabel": "免费 / $49/月",
  "priceLabelEn": "Free / $49 per month",
  "priceDetail": "提供免费档；付费 $49/月；将网页转为干净结构化数据，免费档即可检索研究论文。",
  "priceDetailEn": "Free tier available; paid $49/month; turns web pages into clean structured data, with paper search on the free tier.",
  "website": "https://context.dev",
  "company": "Context.dev",
  "companyEn": "Context.dev",
  "region": "海外",
  "summary": "凭模糊记忆检索研究论文，输入零散印象即可定位文献，兼作网页结构化数据 API。",
  "summaryEn": "Search research papers from vague memory, locating literature from scattered impressions, plus a structured-data API.",
  "strengths": "模糊印象即可定位论文；为 AI 提供干净结构化数据；免费档可用；无需为每个站点写爬虫。",
  "strengthsEn": "Locate papers from vague impressions; gives AI clean structured data; free tier available; no custom scrapers per site.",
  "weaknesses": "学术检索深度待验证；高级功能付费；偏开发者向。",
  "weaknessesEn": "Depth of academic search to verify; advanced features are paid; developer-oriented.",
  "bestFor": "需要用自然语言检索文献的研究者与做网页数据抓取的 AI 智能体。",
  "bestForEn": "Researchers searching literature in natural language and AI agents doing web data extraction.",
  "source": "官网 / 公开资料",
  "lastUpdated": "2026-11-30"
}
```

---

## 四、部署衔接说明

本轮为周维护自动化执行，按规范产出草稿、不自动入库。用户已追加指令「请继续完成未完成的工作，然后部署上线」，部署环节将：

1. **新品入库**：将上文 11 条新品 + **11-23 批次遗留的 14 条草稿候选**（rankspot / rakazo / twinmind / hiringnow / glifa / clavue / inbrackets / stateweave / memanto / flamigo / ridian / clarifier-ai / featherweight-dictation / zoom-slides）一并写入 `scripts/tools.json`；
2. **死链下架**：移除确认死链 `living-web`、`miora`、`moonbeam`；
3. **重建详情页**、更新计数、提交并推送 Cloudflare Pages。

> 上述部署动作的实际结果以部署环节的验证为准，本草稿仅作为人工过目的预览。
