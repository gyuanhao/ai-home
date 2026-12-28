# AI家AI户 · 工具库每周维护草稿报告

**日期：2026-12-28（周一）**  
> ⚠️ **本草稿仅供人工过，未自动入库。** `scripts/tools.json` 在本次草稿环节未做任何改动。

---

## 一、执行摘要

| 项目 | 结果 |
|---|---|
| 工具库总量 | 463 条 / 12 个一级类目 |
| 死链检查 | 全库 463 个 URL 并发扫描（HEAD→GET 回退）+ 阿里/Cloudflare DoH 与双协议二次复核 |
| 扫描分布 | OK 424 / 反爬略过 32 / 初判异常 7 |
| **确认死链** | **2 条**（域名无解析 1 / 连接超时 1） |
| 误报排除 | 5 条（403 bot-block 1 + 证书/TLS/超时抖动 4，均不计入死链） |
| **新品候选** | **14 条**（覆盖 11 个类目，全部官网 curl 实测 200、id/域名零冲突） |

> 重点补充较空类目：翻译语言 2、搜索研究 1、浏览器插件 1、写作内容 1、对话聊天 2；所有条目均来自 2026-12-21～12-28 当周 Product Hunt / 官网公开信息。

---

## 二、死链清单（确认）

| id | name | category | url | 实测状态 |
|---|---|---|---|---|
| `flowise` | Flowise | Agent自动化 | https://flowiseai.com | 🔴 域名无解析记录（DoH Status=0 Answer=[]，NS/SOA 存在但无 A/AAAA；curl rc=6，双协议及 www/docs 子域均无法连接） |
| `inkforge` | INK Editor | 写作内容 | https://inkforall.com | 🔴 连接超时（DoH 有 A=159.203.128.177，但 80/443 TCP 均超时 rc=28，--resolve 直连及 WebFetch 亦失败） |

> 以上 2 条经双协议 GET / `--resolve` / DoH 多次复核确认；建议人工决定下架或替换官网域名。

### 初判异常但复核排除（不计入死链，也不归为疑似死链）

| id | category | url | 复核结论 |
|---|---|---|---|
| `quillbot` | 写作内容 | https://quillbot.com | ✅ 403 bot-block（Cloudflare 拦截），按规则直接略过，不计死链 |
| `browser360-ai` | 浏览器插件 | https://browser.360.cn | ✅ HTTPS TLS rc=35，HTTP 实测 200，DoH 有 CNAME → 存活 |
| `yizhuan` | 写作内容 | https://www.yizhuan.net | ✅ HTTPS 证书不匹配 rc=60，HTTP 实测 200 → 存活（历史已知，建议推动换证） |
| `listen-ink` | 音频语音 | https://listen.ink | ✅ 本地 DNS rc=6 / HTTPS 证书 rc=60，--resolve 后 HTTP 实测 200 → 存活 |
| `zhinao360` | 对话聊天 | https://ai.360.cn | ✅ 首轮超时 rc=28，复测 HTTP/HTTPS 均 200，DoH 有 A → 沙箱抖动误报 |

---

## 三、新品候选草稿（14 条）

覆盖类目：翻译语言 2 / 对话聊天 2 / 办公效率 2 / 浏览器插件 1 / 搜索研究 1 / 写作内容 1 / 音频语音 1 / 视频生成 1 / 设计创意 1 / 编程开发 1 / Agent自动化 1。

> 所有候选已 curl 实测官网可达（HTTP 200）、id 与现库 463 条零冲突、域名零重叠、28 字段齐全、summary 均 ≤ 60 字（最长 55 字）。
> 标注「待核」的付费档位，建议入库前再到官网复核一次。

### 1. Shop Honestly（浏览器插件 · 海外）

- **官网**：https://shop.usehonestly.com
- **定价**：免费　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：免费 Chrome 扩展，把 Reddit/TikTok/YouTube 等站外评价搬到商品页并标注赞助内容。
- **优势**：四大社媒评价按主题聚合且逐条附出处；标注赞助/AI生成内容；支持视频口播转引文与提问；免费无绑卡。
- **不足**：需登录才看多数商品；不鉴别真假评价；仅桌面 Chrome、来源偏欧美，国内平台覆盖有限；会上传浏览商品信息。
- **适合**：买跨境/海外品牌商品前想核对站外口碑的网购用户。

```json
{
  "id": "shop-honestly",
  "name": "Shop Honestly",
  "nameEn": "Shop Honestly",
  "category": "浏览器插件",
  "tags": [
    "购物决策",
    "真实评价",
    "社媒聚合",
    "Chrome扩展",
    "赞助标注"
  ],
  "tagsEn": [
    "Shopping decisions",
    "Real reviews",
    "Social aggregation",
    "Chrome extension",
    "Sponsored labels"
  ],
  "pricing": "free",
  "priceLabel": "免费",
  "priceLabelEn": "Free",
  "priceDetail": "免费 Chrome 扩展、免绑卡；多数商品页需邮箱验证码或 Google 登录才显示观点。首次打开「保留商品历史」默认开启，隐私敏感者需手动关闭。",
  "priceDetailEn": "Free Chrome extension with no card required; email or Google sign-in needed to view opinions on most product pages. 'Keep product history' is on by default and can be turned off.",
  "website": "https://shop.usehonestly.com",
  "company": "Honestly（海外独立团队）",
  "companyEn": "Honestly",
  "region": "海外",
  "summary": "免费 Chrome 扩展，把 Reddit/TikTok/YouTube 等站外评价搬到商品页并标注赞助内容。",
  "summaryEn": "Free Chrome extension bringing Reddit/TikTok/YouTube opinions onto product pages with sponsored labels.",
  "strengths": "四大社媒评价按主题聚合且逐条附出处；标注赞助/AI生成内容；支持视频口播转引文与提问；免费无绑卡。",
  "strengthsEn": "Topic-grouped social opinions with source links; labels sponsored/AI content; extracts video quotes; free with no card.",
  "weaknesses": "需登录才看多数商品；不鉴别真假评价；仅桌面 Chrome、来源偏欧美，国内平台覆盖有限；会上传浏览商品信息。",
  "weaknessesEn": "Login required for most pages; does not verify review authenticity; desktop Chrome and Western sources only; sends product page data to servers.",
  "bestFor": "买跨境/海外品牌商品前想核对站外口碑的网购用户。",
  "bestForEn": "Online shoppers checking off-site word of mouth before buying cross-border or overseas brands.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 2. Gainflow（搜索研究 · 海外）

- **官网**：https://gainflow.ai
- **定价**：免费 1000 credits/月，Starter $19/月　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：面向 AI Agent 的实时网页数据 API/MCP，支持搜索、抓取、改版监控与设计系统提取。
- **优势**：REST/SDK/MCP 全覆盖，Claude/ChatGPT 可直接接入；网页转 Markdown/JSON；按自然语言规则监控变更并推送 Slack/Telegram；域名转 DESIGN.md。
- **不足**：按 credit 计费，高频监控成本累积；无自有搜索索引；动态/反爬站点稳定性待验证。
- **适合**：需要让智能体读取实时网页、盯竞品价格/文档变更的开发者与研究者。

```json
{
  "id": "gainflow",
  "name": "Gainflow",
  "nameEn": "Gainflow",
  "category": "搜索研究",
  "tags": [
    "网页数据API",
    "Agent搜索",
    "变更监控",
    "MCP",
    "设计系统"
  ],
  "tagsEn": [
    "Web data API",
    "Agent search",
    "Change monitoring",
    "MCP",
    "Design system"
  ],
  "pricing": "freemium",
  "priceLabel": "免费 1000 credits/月，Starter $19/月",
  "priceLabelEn": "1,000 free credits/mo, Starter $19/mo",
  "priceDetail": "每月送 1,000 credits、免绑卡；Starter $19/月含 15,000 credits；抓取每页 1 credit（复杂页 2 credits），监控按检查次数扣费。",
  "priceDetailEn": "1,000 free credits/month with no card; Starter $19/mo for 15,000 credits; 1 credit per page (2 for complex), monitors bill per check.",
  "website": "https://gainflow.ai",
  "company": "Gainflow",
  "companyEn": "Gainflow",
  "region": "海外",
  "summary": "面向 AI Agent 的实时网页数据 API/MCP，支持搜索、抓取、改版监控与设计系统提取。",
  "summaryEn": "Live web data API/MCP for AI agents: search, scrape, change monitoring and design-system extraction.",
  "strengths": "REST/SDK/MCP 全覆盖，Claude/ChatGPT 可直接接入；网页转 Markdown/JSON；按自然语言规则监控变更并推送 Slack/Telegram；域名转 DESIGN.md。",
  "strengthsEn": "REST/SDK/MCP with Claude and ChatGPT connectors; Markdown/JSON scraping; plain-language change alerts; domain to DESIGN.md.",
  "weaknesses": "按 credit 计费，高频监控成本累积；无自有搜索索引；动态/反爬站点稳定性待验证。",
  "weaknessesEn": "Credit-based costs add up for heavy monitoring; no proprietary search index; reliability on dynamic or bot-protected sites unverified.",
  "bestFor": "需要让智能体读取实时网页、盯竞品价格/文档变更的开发者与研究者。",
  "bestForEn": "Developers and researchers whose agents need live web pages and competitor price/doc change alerts.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 3. YoLearn Live Tutor（翻译语言 · 海外）

- **官网**：https://www.yolearn.ai
- **定价**：首月 ₹0，之后 ₹500/月起　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：印度 AI 家教，语音对话配合白板手绘讲解，覆盖 1–12 年级与 JEE/NEET，支持 22 种印度语言。
- **优势**：边说边画的多模态讲解；对齐 NCERT/CBSE 大纲；含练习题、闪卡与模拟考；多语言语音互动。
- **不足**：课程紧扣印度教材，中文/国际课程适配有限；首月后自动续费 ₹500/月；内容偏 K12 应试。
- **适合**：印度 CBSE/JEE/NEET 学生及需要口语化、可视化讲解的语言与学科学习者。

```json
{
  "id": "yolearn-live-tutor",
  "name": "YoLearn Live Tutor",
  "nameEn": "YoLearn Live Tutor",
  "category": "翻译语言",
  "tags": [
    "AI家教",
    "语音对话",
    "白板讲解",
    "多语言",
    "K12"
  ],
  "tagsEn": [
    "AI tutor",
    "Voice conversation",
    "Sketchpad teaching",
    "Multilingual",
    "K12"
  ],
  "pricing": "freemium",
  "priceLabel": "首月 ₹0，之后 ₹500/月起",
  "priceLabelEn": "₹0 first month, then from ₹500/mo",
  "priceDetail": "注册送 20 Tokens；Starter 首月 ₹0 后 ₹500/月（500 tokens）；Pro ₹1,000/月（1000+200 tokens）；Elite ₹2,000/月（2000+500 tokens）。",
  "priceDetailEn": "20 free tokens on signup; Starter ₹0 first month then ₹500/mo (500 tokens); Pro ₹1,000/mo; Elite ₹2,000/mo.",
  "website": "https://www.yolearn.ai",
  "company": "YoLearn.AI（印度）",
  "companyEn": "YoLearn.AI",
  "region": "海外",
  "summary": "印度 AI 家教，语音对话配合白板手绘讲解，覆盖 1–12 年级与 JEE/NEET，支持 22 种印度语言。",
  "summaryEn": "Indian AI tutor with voice conversation and sketchpad explanations for Classes 1–12 and JEE/NEET in 22 Indian languages.",
  "strengths": "边说边画的多模态讲解；对齐 NCERT/CBSE 大纲；含练习题、闪卡与模拟考；多语言语音互动。",
  "strengthsEn": "Talk-and-sketch multimodal teaching; NCERT/CBSE aligned; quizzes, flashcards and mock tests; multilingual voice interaction.",
  "weaknesses": "课程紧扣印度教材，中文/国际课程适配有限；首月后自动续费 ₹500/月；内容偏 K12 应试。",
  "weaknessesEn": "Tied to Indian curriculum with limited Chinese/international coverage; auto-renews at ₹500/mo; exam-oriented K12 focus.",
  "bestFor": "印度 CBSE/JEE/NEET 学生及需要口语化、可视化讲解的语言与学科学习者。",
  "bestForEn": "CBSE/JEE/NEET students and learners wanting spoken, visual explanations of language or school subjects.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 4. 无机翻译（翻译语言 · 国内）

- **官网**：https://github.com/wuji-craft/wuji-translate
- **定价**：免费开源（自备模型 API）　|　**地区**：国内　|　**来源**：公开资料 / 官网
- **简介**：开源免费 BYOK 双语翻译扩展，支持网页、划词、字幕与术语库，Key 和缓存全留本地。
- **优势**：零订阅、无账号；双语/仅译文切换；自定义术语库与站点规则；本地译文缓存省 Token；视频双语字幕。
- **不足**：需自备并配置模型 API Key；用户基数小、社区较新；以 Chrome 扩展为主，多浏览器适配待核。
- **适合**：重视隐私、已有模型 API、想低成本读外文网页与视频的国内用户。

```json
{
  "id": "wuji-translate",
  "name": "无机翻译",
  "nameEn": "Wuji Translate",
  "category": "翻译语言",
  "tags": [
    "双语对照",
    "开源",
    "BYOK",
    "术语库",
    "隐私优先"
  ],
  "tagsEn": [
    "Bilingual reading",
    "Open source",
    "BYOK",
    "Glossary",
    "Privacy-first"
  ],
  "pricing": "free",
  "priceLabel": "免费开源（自备模型 API）",
  "priceLabelEn": "Free open source (BYOK)",
  "priceDetail": "GPL-3.0 开源、无账号无会员；填入自有大模型 API Key 即可使用，费用按所选模型接口自付，译文缓存本地。",
  "priceDetailEn": "GPL-3.0 open source, no account or subscription; bring your own model API key and pay the provider directly; local translation cache.",
  "website": "https://github.com/wuji-craft/wuji-translate",
  "company": "wuji-craft（国内开源社区）",
  "companyEn": "wuji-craft",
  "region": "国内",
  "summary": "开源免费 BYOK 双语翻译扩展，支持网页、划词、字幕与术语库，Key 和缓存全留本地。",
  "summaryEn": "Open-source BYOK bilingual translation extension for web pages, selection, subtitles and glossaries with local-only data.",
  "strengths": "零订阅、无账号；双语/仅译文切换；自定义术语库与站点规则；本地译文缓存省 Token；视频双语字幕。",
  "strengthsEn": "No subscription or signup; bilingual mode and glossary; per-site rules; local cache saves tokens; bilingual video subtitles.",
  "weaknesses": "需自备并配置模型 API Key；用户基数小、社区较新；以 Chrome 扩展为主，多浏览器适配待核。",
  "weaknessesEn": "Requires configuring your own model API key; small user base; mainly Chrome, other browser support to verify.",
  "bestFor": "重视隐私、已有模型 API、想低成本读外文网页与视频的国内用户。",
  "bestForEn": "Privacy-conscious Chinese users with an existing model API who read foreign web pages and videos.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 5. Quibble（写作内容 · 海外）

- **官网**：https://www.goquibble.com
- **定价**：免费阅读与创作（作者按章获酬）　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：沉浸式小说读写平台，把人物/地点/势力资料卡随剧情解锁，配乐与插画营造氛围。
- **优势**：设定卡随章节渐进解锁避免剧透；配乐与美术氛围；作者可逐章发布并按章获酬；无独占要求、免注册试读。
- **不足**：偏英文小说/奇幻品类；未强调 AI 辅助写作能力，本质是互动阅读平台；新平台内容量有限。
- **适合**：喜欢边读边查世界观设定的奇幻读者，以及想按章发布连载的独立作者。

```json
{
  "id": "quibble",
  "name": "Quibble",
  "nameEn": "Quibble",
  "category": "写作内容",
  "tags": [
    "互动小说",
    "世界观卡片",
    "按章发布",
    "沉浸阅读",
    "创作平台"
  ],
  "tagsEn": [
    "Interactive fiction",
    "Worldbuilding cards",
    "Serial publishing",
    "Immersive reading",
    "Writing platform"
  ],
  "pricing": "freemium",
  "priceLabel": "免费阅读与创作（作者按章获酬）",
  "priceLabelEn": "Free to read and create (authors paid per chapter)",
  "priceDetail": "官网主打免费阅读与创建世界卡片、免注册试读；作者可选择全书或按章发布并按章节获得报酬，具体付费细则以官网为准（待核）。",
  "priceDetailEn": "Free to read and build world cards without an account; authors may publish chapter-by-chapter and earn per chapter; detailed terms to verify.",
  "website": "https://www.goquibble.com",
  "company": "Quibble",
  "companyEn": "Quibble",
  "region": "海外",
  "summary": "沉浸式小说读写平台，把人物/地点/势力资料卡随剧情解锁，配乐与插画营造氛围。",
  "summaryEn": "Immersive fiction platform where character, place and faction cards unlock as you read, with music and art.",
  "strengths": "设定卡随章节渐进解锁避免剧透；配乐与美术氛围；作者可逐章发布并按章获酬；无独占要求、免注册试读。",
  "strengthsEn": "Progressive lore cards avoid spoilers; music and art atmosphere; chapter-by-chapter publishing with per-chapter pay; no exclusivity.",
  "weaknesses": "偏英文小说/奇幻品类；未强调 AI 辅助写作能力，本质是互动阅读平台；新平台内容量有限。",
  "weaknessesEn": "English-language fiction/fantasy focus; not primarily an AI writing assistant; small catalog on a new platform.",
  "bestFor": "喜欢边读边查世界观设定的奇幻读者，以及想按章发布连载的独立作者。",
  "bestForEn": "Fantasy readers who want lore at their fingertips and indie authors publishing serialized fiction.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 6. rex-chat（对话聊天 · 海外）

- **官网**：https://github.com/gabeperez/rex-chat
- **定价**：免费开源　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：把 Rex 中 Claude Code/Codex 会话变成 iMessage 式聊天，方便手机审批。
- **优势**：权限请求变可点击卡片；手机端带方向键/Enter/Esc；回复与待办推送通知；免费开源，底层终端持续运行。
- **不足**：仅为 Rex 第三方附加组件，非官方出品；依赖 Rex 环境；移动端能力受终端限制。
- **适合**：需要外出时用手机盯编码智能体进度、点选审批的开发者。

```json
{
  "id": "rex-chat",
  "name": "rex-chat",
  "nameEn": "rex-chat",
  "category": "对话聊天",
  "tags": [
    "移动端",
    "编码智能体",
    "开源",
    "权限审批",
    "iMessage式"
  ],
  "tagsEn": [
    "Mobile",
    "Coding agents",
    "Open source",
    "Approval cards",
    "iMessage-style"
  ],
  "pricing": "free",
  "priceLabel": "免费开源",
  "priceLabelEn": "Free open source",
  "priceDetail": "免费开源独立插件，无订阅费用；需搭配 Rex 终端环境使用。",
  "priceDetailEn": "Free open-source add-on with no subscription; requires the Rex terminal environment.",
  "website": "https://github.com/gabeperez/rex-chat",
  "company": "gabeperez（独立开源）",
  "companyEn": "gabeperez",
  "region": "海外",
  "summary": "把 Rex 中 Claude Code/Codex 会话变成 iMessage 式聊天，方便手机审批。",
  "summaryEn": "Turns Rex Claude Code/Codex/Antigravity sessions into an iMessage-like chat for phone approvals.",
  "strengths": "权限请求变可点击卡片；手机端带方向键/Enter/Esc；回复与待办推送通知；免费开源，底层终端持续运行。",
  "strengthsEn": "Approval requests become tappable cards; on-screen arrow/Enter/Esc keys; push notifications; free and open source.",
  "weaknesses": "仅为 Rex 第三方附加组件，非官方出品；依赖 Rex 环境；移动端能力受终端限制。",
  "weaknessesEn": "Unofficial third-party add-on for Rex only; tied to Rex environment; mobile features limited by terminal backend.",
  "bestFor": "需要外出时用手机盯编码智能体进度、点选审批的开发者。",
  "bestForEn": "Developers who need to monitor coding agents and tap approvals from their phone.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 7. Ozzybot（对话聊天 · 海外）

- **官网**：https://ozzybot.com
- **定价**：免费档无期限，付费档见官网（待核）　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：基于自有网站与文档回答访客的客服机器人，支持英/法/西/阿语并标注答案来源。
- **优势**：按文档段落作答并可溯源；能收集联系方式、预约会议并转人工；兼容 WordPress/Shopify/Webflow；免费档长期可用。
- **不足**：官方未明示中文支持；回答质量受文档切分影响；付费档位细节未公开（待核）。
- **适合**：需要 24/7 官网问答与线索收集、且希望每个答案可追溯来源的小企业。

```json
{
  "id": "ozzybot",
  "name": "Ozzybot",
  "nameEn": "Ozzybot",
  "category": "对话聊天",
  "tags": [
    "网站客服",
    "文档问答",
    "线索收集",
    "多语言",
    "来源溯源"
  ],
  "tagsEn": [
    "Website chatbot",
    "Document QA",
    "Lead capture",
    "Multilingual",
    "Source citations"
  ],
  "pricing": "freemium",
  "priceLabel": "免费档无期限，付费档见官网（待核）",
  "priceLabelEn": "Free plan with no expiry; paid tiers on site (to verify)",
  "priceDetail": "免费计划无截止日期、免信用卡；更高用量/功能的付费档位官网未公开明细，入库前建议复核。",
  "priceDetailEn": "Free plan with no deadline and no credit card; paid tier details not published clearly, verify before listing.",
  "website": "https://ozzybot.com",
  "company": "Ozzybot",
  "companyEn": "Ozzybot",
  "region": "海外",
  "summary": "基于自有网站与文档回答访客的客服机器人，支持英/法/西/阿语并标注答案来源。",
  "summaryEn": "Website chatbot answering from your own pages and docs in four languages with source citations.",
  "strengths": "按文档段落作答并可溯源；能收集联系方式、预约会议并转人工；兼容 WordPress/Shopify/Webflow；免费档长期可用。",
  "strengthsEn": "Passage-based grounded answers with source links; captures leads, books meetings and hands off; works with major CMS; durable free tier.",
  "weaknesses": "官方未明示中文支持；回答质量受文档切分影响；付费档位细节未公开（待核）。",
  "weaknessesEn": "No stated Chinese support; answer quality depends on document chunking; paid tier details unpublished.",
  "bestFor": "需要 24/7 官网问答与线索收集、且希望每个答案可追溯来源的小企业。",
  "bestForEn": "Small businesses needing 24/7 site Q&A and lead capture with verifiable answer sources.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 8. Speechless（音频语音 · 海外）

- **官网**：https://speechless.ajt.dev
- **定价**：免费开源　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：Mac 静音听写，用摄像头读唇语并本地加标点，麦克风全程关闭，英文离线可用。
- **优势**：完全静音不收音；本地离线、隐私友好；按住右键即说即贴；适合开放办公室与通勤场景。
- **不足**：目前仅支持英文；需 Apple 芯片 Mac + macOS 14+；准确率受光线、角度与遮挡影响。
- **适合**：在办公室、图书馆等不便出声环境向 Codex/Claude 输入长提示词的 Mac 用户。

```json
{
  "id": "speechless",
  "name": "Speechless",
  "nameEn": "Speechless",
  "category": "音频语音",
  "tags": [
    "静音听写",
    "读唇语",
    "离线",
    "开源",
    "隐私"
  ],
  "tagsEn": [
    "Silent dictation",
    "Lip reading",
    "Offline",
    "Open source",
    "Privacy"
  ],
  "pricing": "free",
  "priceLabel": "免费开源",
  "priceLabelEn": "Free open source",
  "priceDetail": "免费开源、本地离线运行，无订阅与账号；需 Apple 芯片 Mac（macOS 14+）并授予摄像头权限。",
  "priceDetailEn": "Free, open source and fully offline with no account; requires Apple-silicon Mac (macOS 14+) and camera access.",
  "website": "https://speechless.ajt.dev",
  "company": "ajt（独立开源）",
  "companyEn": "ajt",
  "region": "海外",
  "summary": "Mac 静音听写，用摄像头读唇语并本地加标点，麦克风全程关闭，英文离线可用。",
  "summaryEn": "Silent Mac dictation reading lips via camera with local punctuation; microphone stays off, offline English.",
  "strengths": "完全静音不收音；本地离线、隐私友好；按住右键即说即贴；适合开放办公室与通勤场景。",
  "strengthsEn": "Fully silent with microphone off; local offline processing; hold-to-dictate and paste; ideal for open offices.",
  "weaknesses": "目前仅支持英文；需 Apple 芯片 Mac + macOS 14+；准确率受光线、角度与遮挡影响。",
  "weaknessesEn": "English only; Apple-silicon Mac with macOS 14+ required; accuracy varies with lighting and angle.",
  "bestFor": "在办公室、图书馆等不便出声环境向 Codex/Claude 输入长提示词的 Mac 用户。",
  "bestForEn": "Mac users dictating long prompts to Codex/Claude in offices or libraries where speaking is awkward.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 9. HeyMint（办公效率 · 海外）

- **官网**：https://hey-mint.pages.dev
- **定价**：免费开源 GPL-3.0（自备模型 Key）　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：住在 Mac 刘海里的开源语音助手，可点网页、找文件、记纪要并审批 Claude Code 操作。
- **优势**：语音唤醒+按键通话；无需会议机器人即可生成纪要；刘海栏集成音乐/日历/文件与审批；手机可远程下指令。
- **不足**：需 Apple 芯片 + macOS 14.2+；需自备模型 Key；项目较新，长期维护与稳定性待观察。
- **适合**：想在 Mac 上用语音统一调度文件、日程与编码智能体的极客用户。

```json
{
  "id": "hey-mint",
  "name": "HeyMint",
  "nameEn": "Hey Mint",
  "category": "办公效率",
  "tags": [
    "语音助手",
    "Mac刘海",
    "开源",
    "会议纪要",
    "BYOK"
  ],
  "tagsEn": [
    "Voice assistant",
    "Mac notch",
    "Open source",
    "Meeting notes",
    "BYOK"
  ],
  "pricing": "free",
  "priceLabel": "免费开源 GPL-3.0（自备模型 Key）",
  "priceLabelEn": "Free GPL-3.0 (BYOK)",
  "priceDetail": "免费开源（GPL-3.0），配自有免费 Gemini Key 即可用；需 Apple 芯片 Mac 与 macOS 14.2+。",
  "priceDetailEn": "Free GPL-3.0 open source; works with your own free Gemini API key; Apple-silicon Mac with macOS 14.2+.",
  "website": "https://hey-mint.pages.dev",
  "company": "Hey Mint（开源社区）",
  "companyEn": "Hey Mint",
  "region": "海外",
  "summary": "住在 Mac 刘海里的开源语音助手，可点网页、找文件、记纪要并审批 Claude Code 操作。",
  "summaryEn": "Open-source voice assistant in the Mac notch: clicks pages, finds files, takes notes and approves Claude Code actions.",
  "strengths": "语音唤醒+按键通话；无需会议机器人即可生成纪要；刘海栏集成音乐/日历/文件与审批；手机可远程下指令。",
  "strengthsEn": "Wake-word and push-to-talk; bot-free meeting notes; notch hub for music, calendar, files and approvals; remote phone commands.",
  "weaknesses": "需 Apple 芯片 + macOS 14.2+；需自备模型 Key；项目较新，长期维护与稳定性待观察。",
  "weaknessesEn": "Apple-silicon Mac with macOS 14.2+; bring your own model key; young project with maintenance risk.",
  "bestFor": "想在 Mac 上用语音统一调度文件、日程与编码智能体的极客用户。",
  "bestForEn": "Power users who want one voice interface for files, calendar and coding agents on Mac.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 10. Google Flow Agent（视频生成 · 海外）

- **官网**：https://flow.google.com
- **定价**：随 Google AI Ultra 订阅开放　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：Google Flow 新智能体，一次聊天规划并生成最长 60 秒带配音与配乐的多镜头视频。
- **优势**：自动生成分镜、解说配音与 Lyria 背景音乐；可按镜头/标题局部修改不必重做；支持 16:9/9:16/1:1 导出。
- **不足**：仅 Google AI Ultra 订阅可用，门槛高；桌面网页端测试阶段；单次时长上限 60 秒。
- **适合**：需要快速产出带旁白与配乐营销短片、且已是 Google AI Ultra 订阅者的创作者。

```json
{
  "id": "google-flow-agent",
  "name": "Google Flow Agent",
  "nameEn": "Google Flow Agent",
  "category": "视频生成",
  "tags": [
    "视频智能体",
    "多镜头",
    "配音配乐",
    "分镜编辑",
    "Google"
  ],
  "tagsEn": [
    "Video agent",
    "Multi-shot",
    "Voice & music",
    "Shot editing",
    "Google"
  ],
  "pricing": "paid",
  "priceLabel": "随 Google AI Ultra 订阅开放",
  "priceLabelEn": "Included with Google AI Ultra",
  "priceDetail": "目前仅向 Google AI Ultra 订阅用户的桌面网页端开放测试，预计 2027 年初扩大范围；具体订阅价格以 Google 官网为准。",
  "priceDetailEn": "Currently in beta for Google AI Ultra subscribers on desktop web, with wider rollout expected in early 2027; see Google for pricing.",
  "website": "https://flow.google.com",
  "company": "Google",
  "companyEn": "Google",
  "region": "海外",
  "summary": "Google Flow 新智能体，一次聊天规划并生成最长 60 秒带配音与配乐的多镜头视频。",
  "summaryEn": "Google Flow agent planning and generating up to 60-second multi-shot videos with voiceover and music in one chat.",
  "strengths": "自动生成分镜、解说配音与 Lyria 背景音乐；可按镜头/标题局部修改不必重做；支持 16:9/9:16/1:1 导出。",
  "strengthsEn": "Auto storyboard, voiceover and Lyria soundtrack; edit a single shot or title without regenerating; 16:9/9:16/1:1 export.",
  "weaknesses": "仅 Google AI Ultra 订阅可用，门槛高；桌面网页端测试阶段；单次时长上限 60 秒。",
  "weaknessesEn": "Google AI Ultra subscription required; desktop-web beta only; 60-second cap per video.",
  "bestFor": "需要快速产出带旁白与配乐营销短片、且已是 Google AI Ultra 订阅者的创作者。",
  "bestForEn": "Google AI Ultra subscribers needing quick narrated, scored marketing clips.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 11. Playyy（设计创意 · 海外）

- **官网**：https://playyy.ai
- **定价**：免费起步，付费档见官网（待核）　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：统一 AI 画布生成可编辑图层的设计、演示与网站，粘贴网址即可套用品牌规范。
- **优势**：输出真实图层可逐项修改或圈选局部改；粘贴网站链接即套用 Logo/配色/字体；支持导入 PDF/Office 与导出 PPT/PDF；PH 12/23 日榜第一。
- **不足**：付费档位明细未公示（待核）；复杂版式与中文排版效果待验证；功能面较广，上手需适应。
- **适合**：无设计师支持、需批量产出社媒图/产品图/PPT 的营销人员与电商卖家。

```json
{
  "id": "playyy",
  "name": "Playyy",
  "nameEn": "Playyy",
  "category": "设计创意",
  "tags": [
    "AI设计画布",
    "可编辑图层",
    "演示文稿",
    "品牌套装",
    "产品图"
  ],
  "tagsEn": [
    "AI design canvas",
    "Editable layers",
    "Presentations",
    "Brand kit",
    "Product photos"
  ],
  "pricing": "freemium",
  "priceLabel": "免费起步，付费档见官网（待核）",
  "priceLabelEn": "Free to start; paid tiers to verify",
  "priceDetail": "官网标注 Free to start、免绑卡；付费档位明细未在首页公示，入库前建议复核。",
  "priceDetailEn": "Advertised as free to start with no credit card; paid tier details not shown on homepage, verify before listing.",
  "website": "https://playyy.ai",
  "company": "Playyy",
  "companyEn": "Playyy",
  "region": "海外",
  "summary": "统一 AI 画布生成可编辑图层的设计、演示与网站，粘贴网址即可套用品牌规范。",
  "summaryEn": "One AI canvas producing editable designs, decks and sites with one-click brand-kit application.",
  "strengths": "输出真实图层可逐项修改或圈选局部改；粘贴网站链接即套用 Logo/配色/字体；支持导入 PDF/Office 与导出 PPT/PDF；PH 12/23 日榜第一。",
  "strengthsEn": "Real editable layers and circular local edits; paste a URL to apply brand kit; PDF/Office import and PPT/PDF export; PH #1 on Dec 23.",
  "weaknesses": "付费档位明细未公示（待核）；复杂版式与中文排版效果待验证；功能面较广，上手需适应。",
  "weaknessesEn": "Paid pricing not published (to verify); complex layouts and Chinese typography unverified; broad feature set has a learning curve.",
  "bestFor": "无设计师支持、需批量产出社媒图/产品图/PPT 的营销人员与电商卖家。",
  "bestForEn": "Marketers and e-commerce sellers without designers who need batch social graphics, product shots and decks.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 12. Lelu（编程开发 · 海外）

- **官网**：https://lelu-ai.com
- **定价**：自托管 MIT 免费；Cloud 每月 1000 次免费　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：开源 AI 智能体授权引擎，在 Claude Code/Codex/MCP 调用前拦截危险操作并留审计日志。
- **优势**：在模型之外执行 YAML/Rego/Cedar 策略；allow/人工审批/拒绝/改道四种裁决与注入筛查；签名链式审计日志；MIT 自托管免费。
- **不足**：Hook 无法看见脚本内部动作，非沙箱替代品；人工审批与 Slack 审批需自托管；企业策略配置有学习成本。
- **适合**：让编码智能体碰生产环境前需要一道可审计权限闸门的开发团队。

```json
{
  "id": "lelu",
  "name": "Lelu",
  "nameEn": "Lelu",
  "category": "编程开发",
  "tags": [
    "权限护栏",
    "AI Agent安全",
    "MCP代理",
    "审计日志",
    "开源"
  ],
  "tagsEn": [
    "Authorization guardrails",
    "Agent security",
    "MCP proxy",
    "Audit log",
    "Open source"
  ],
  "pricing": "freemium",
  "priceLabel": "自托管 MIT 免费；Cloud 每月 1000 次免费",
  "priceLabelEn": "Free MIT self-host; Cloud 1,000 free calls/mo",
  "priceDetail": "自托管引擎/SDK/MCP/面板全部 MIT 永久免费；Lelu Cloud 每月 1,000 次免费免绑卡，团队托管另付费。",
  "priceDetailEn": "Self-hosted engine, SDKs, MCP server and dashboard are MIT free forever; Lelu Cloud gives 1,000 free calls/mo, paid team plans available.",
  "website": "https://lelu-ai.com",
  "company": "Lelu",
  "companyEn": "Lelu",
  "region": "海外",
  "summary": "开源 AI 智能体授权引擎，在 Claude Code/Codex/MCP 调用前拦截危险操作并留审计日志。",
  "summaryEn": "Open-source authorization engine blocking dangerous Claude Code/Codex/MCP tool calls with signed audit logs.",
  "strengths": "在模型之外执行 YAML/Rego/Cedar 策略；allow/人工审批/拒绝/改道四种裁决与注入筛查；签名链式审计日志；MIT 自托管免费。",
  "strengthsEn": "Out-of-model YAML/Rego/Cedar policies; allow/review/deny/compute decisions plus injection screen; signed chained audit log; MIT self-host.",
  "weaknesses": "Hook 无法看见脚本内部动作，非沙箱替代品；人工审批与 Slack 审批需自托管；企业策略配置有学习成本。",
  "weaknessesEn": "Hooks cannot inspect inside scripts, so not a sandbox; approvals need self-hosting; enterprise policy setup takes effort.",
  "bestFor": "让编码智能体碰生产环境前需要一道可审计权限闸门的开发团队。",
  "bestForEn": "Engineering teams wanting an auditable permission gate before coding agents touch production.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 13. n8n Werk（Agent自动化 · 海外）

- **官网**：https://github.com/n8n-io/werk
- **定价**：免费开源 Apache-2.0（研究预览）　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：开源桌面工作区，并行运行多个编码智能体与机器人，并在产物上直接评论。
- **优势**：并行编排多个编码 Agent；支持自有订阅/API Key/本地模型；可连 Linear/Slack/Notion；直接在图表与原型上评论。
- **不足**：仅 Mac（Apple Silicon）与 Linux；研究预览版，功能与稳定性可能变化；暂不支持 Windows。
- **适合**：同时跑多个编码智能体、需要集中评审图表与原型产物的开发团队。

```json
{
  "id": "n8n-werk",
  "name": "n8n Werk",
  "nameEn": "n8n Werk",
  "category": "Agent自动化",
  "tags": [
    "多智能体",
    "开源桌面",
    "并行编排",
    "产物评审",
    "Apache-2.0"
  ],
  "tagsEn": [
    "Multi-agent",
    "Open-source desktop",
    "Parallel orchestration",
    "Artifact review",
    "Apache-2.0"
  ],
  "pricing": "free",
  "priceLabel": "免费开源 Apache-2.0（研究预览）",
  "priceLabelEn": "Free Apache-2.0 (research preview)",
  "priceDetail": "n8n Labs 研究预览版，免费开源（Apache-2.0）；支持 Claude/ChatGPT 订阅、API Key 或本地模型，无额外订阅费。",
  "priceDetailEn": "Free Apache-2.0 research preview from n8n Labs; works with Claude/ChatGPT subscriptions, API keys or local models.",
  "website": "https://github.com/n8n-io/werk",
  "company": "n8n Labs",
  "companyEn": "n8n Labs",
  "region": "海外",
  "summary": "开源桌面工作区，并行运行多个编码智能体与机器人，并在产物上直接评论。",
  "summaryEn": "Open-source desktop workspace running coding agents and bots in parallel with inline comments on artifacts.",
  "strengths": "并行编排多个编码 Agent；支持自有订阅/API Key/本地模型；可连 Linear/Slack/Notion；直接在图表与原型上评论。",
  "strengthsEn": "Parallel coding agents; bring your own subscription, API key or local model; Linear/Slack/Notion integrations; comment on charts and prototypes.",
  "weaknesses": "仅 Mac（Apple Silicon）与 Linux；研究预览版，功能与稳定性可能变化；暂不支持 Windows。",
  "weaknessesEn": "Apple-silicon Mac and Linux only; research preview with evolving features; no Windows support yet.",
  "bestFor": "同时跑多个编码智能体、需要集中评审图表与原型产物的开发团队。",
  "bestForEn": "Teams running multiple coding agents who want one place to review generated charts and prototypes.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

### 14. Call.md（办公效率 · 海外）

- **官网**：https://videodb.io/apps/call-md
- **定价**：依赖 VideoDB 积分（用完需充值，档位待核）　|　**地区**：海外　|　**来源**：公开资料 / 官网
- **简介**：无机器人入会的会议记录桌面端，实时转写、发言中教练提示并导出本地 Markdown 文件夹。
- **优势**：本机录音不派机器人参会；支持 17 种语言实时转写（含中文）；通话中直接问 Claude/ChatGPT；会议落盘为 Markdown；支持 Win/Mac/Ubuntu。
- **不足**：需 VideoDB 账号与积分；录音与转写上传云端；教练提示可关闭；Ubuntu 仅录音频。
- **适合**：希望会议纪要直接进 Markdown 知识库、并在通话中实时获取提醒的销售与产品经理。

```json
{
  "id": "call-md",
  "name": "Call.md",
  "nameEn": "Call.md",
  "category": "办公效率",
  "tags": [
    "会议记录",
    "实时转写",
    "Markdown",
    "发言教练",
    "无机器人"
  ],
  "tagsEn": [
    "Meeting notes",
    "Live transcript",
    "Markdown",
    "Live coach",
    "No bot"
  ],
  "pricing": "freemium",
  "priceLabel": "依赖 VideoDB 积分（用完需充值，档位待核）",
  "priceLabelEn": "Uses VideoDB credits (top-up required; pricing to verify)",
  "priceDetail": "需 VideoDB 账号，录音消耗 VideoDB 积分，用完可在应用内充值；具体充值档位官网未明示（待核）。",
  "priceDetailEn": "Requires a VideoDB account; recordings consume VideoDB credits with in-app top-up; exact credit pricing not published (to verify).",
  "website": "https://videodb.io/apps/call-md",
  "company": "VideoDB",
  "companyEn": "VideoDB",
  "region": "海外",
  "summary": "无机器人入会的会议记录桌面端，实时转写、发言中教练提示并导出本地 Markdown 文件夹。",
  "summaryEn": "Bot-free desktop meeting recorder with live transcript, real-time coaching and local Markdown folders.",
  "strengths": "本机录音不派机器人参会；支持 17 种语言实时转写（含中文）；通话中直接问 Claude/ChatGPT；会议落盘为 Markdown；支持 Win/Mac/Ubuntu。",
  "strengthsEn": "Records locally with no meeting bot; 17 languages including Chinese; ask Claude/ChatGPT mid-call; Markdown folders; Win/Mac/Ubuntu.",
  "weaknesses": "需 VideoDB 账号与积分；录音与转写上传云端；教练提示可关闭；Ubuntu 仅录音频。",
  "weaknessesEn": "VideoDB account and credits required; audio/transcripts go to cloud; coach tips can be distracting; Ubuntu is audio-only.",
  "bestFor": "希望会议纪要直接进 Markdown 知识库、并在通话中实时获取提醒的销售与产品经理。",
  "bestForEn": "Sales and PMs wanting meeting notes as local Markdown files plus real-time coaching during calls.",
  "affiliate": false,
  "affiliateUrl": "",
  "editorNote": "",
  "source": "公开资料 / 官网",
  "lastUpdated": "2026-12-28"
}
```

---

## 四、人工复核提示

1. **死链处理**：`flowise` 的 GitHub 仓库仍活跃，建议核实官网是否迁移/暂停托管后再决定改链或下架；`inkforge`（INK Editor）域名有 A 记录但主机不响应，建议二次从境外网络确认。
2. **定价待核**：`ozzybot`、`playyy`、`call-md`、`quibble` 的付费档位未在官网首页完整公示，入库前请再核一次。
3. **同名辨析**：本周 PH 的 `Agentcall`（agentcall.dev，会议机器人）与库中可能存在的电话 API 服务 `AgentCall`（agentcall.co）为不同产品，本批未纳入以免混淆。
4. **纯 JSON 副本**：`scripts/_draft_newtools_1228.json`（含 `tools` 数组，28 字段对齐现库 schema），便于程序化合并。
