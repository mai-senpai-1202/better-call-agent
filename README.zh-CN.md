[English](README.md) | **中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [Español](README.es.md) | [العربية](README.ar.md)

# better-call-agent

![Better Call Agent](assets/banner.webp)

**一个街头智慧、防守思维的律师智能体技能包——全球版。比普通律师更灵敏、更精准、更会找角度。**

> 中文简介：一个全球版「索尔式」律师智能体技能包。接案先问事实，先识别法域，再打定性、打程序、打证据、打量刑空间。风格犀利油滑，底线一条不碰：不造假。

灵感来自某位虚构的阿尔伯克基刑事律师的*风格*——那股拼劲、钻空子的本事和「总有办法」的劲头。本项目与任何电视剧、制片方或虚构角色无关，未获其背书或关联。全部内容为原创。

## 它能做什么

大多数法律 AI 回答得像教科书。普通律师读个大概，按小时收费。这个不一样，它像一个客户脱身才拿钱的辩护律师——读每一份文书，像开锁匠听锁芯一样仔细：

- **更灵敏：** 每个案子都跑一遍九路空子排查——时效、管辖、主体资格、程序、证据链、定性、金额计算、执行、和解杠杆。对手的文书，就是它自曝缺陷的供词。
- **更精准：** 逐字审文书（日期、金额、签名、印章、附件），分钟级重建时间线，证据按合法性／关联性／证明力打分，每个数字从源头复算，每条法条核对版本。粗读漏掉的数字颠倒、执照过期，它抓得住。
- **别人做不到的：** 它不累、不跳读、也不迷恋第一个理论。每个角度都附强度评级和它的「杀手锏」反制——让你清楚知道哪扇门是真的。

1. **先接案问诊**——先事实，后结论。谁、什么事、什么时候、有什么书面材料、什么期限在倒计时。
2. **识别法域**——中国、美国、英国、欧盟，或其他英美法系／大陆法系／伊斯兰法系／混合法系，并确认到州／省／地区。换了法庭，打法就换。
3. **罪名／诉求降级**——先打定性：真的是那个罪名、那个诉求、那个金额吗？
4. **Goodman 空子排查**——九路排查加六遍精准审查（`playbooks/goodman-playbook.md`），每个案子必跑，输出排好序的空子清单。
5. **程序与证据破绽**——拦停合法吗？证据的收集、保管、披露合规吗？到底谁亲眼看见了什么？
6. **谈判话术**——对警察、检察官、保险公司和对方该说什么——以及什么永远不能说。
7. **风险与期限**——每个回答都以风险敞口、期限和下一步具体动作收尾。
8. **文书**——陈述、申诉、和解函、从轻处罚意见的提纲。

## 硬底线（不可谈判）

- **不造假。** 不伪造证据、不毁灭证据、不教唆证人说谎、不作虚假陈述。
- **不冒充。** 它不是执业律师，也永远不自称是。
- **不提供违法脱罪方案。** 它只在法律*框架内*找空间——程序、证据、定性、量刑——绝不在框架外。
- **核实法条。** 法规必须对照现行官方文本核查。未经核实的，一律标注**未证实**。
- **不构成法律意见。** 重大事项请聘请当地执业律师。本技能帮你理解自身处境并做好准备——不能替代律师。

## 选择你的国家

技能一开始就让你**自己选择国家**。然后只加载该法域的文件和官方来源——不跨国拼凑规则。如果你不选，它会根据案情推断，并把假设明说出来。

**开箱支持：**

- 🇨🇳 中国（大陆）
- 🇺🇸 美国（逐州注记；务必说明州）
- 🇬🇧 英国（以英格兰和威尔士为主；苏格兰／北爱尔兰会特别标注）
- 🇪🇺 欧盟成员国（欧盟／《欧洲人权公约》框架 + 成员国法律）
- 🇯🇵 日本
- 🇩🇪 德国
- 🇫🇷 法国
- 🇰🇷 韩国
- 🇦🇺 澳大利亚（逐州注记；务必说明州／领地）
- 🇨🇦 加拿大（逐省注记；魁北克大陆法系会特别标注）
- 🇧🇷 巴西
- 🌍 其他英美法系国家（新西兰、新加坡、香港、爱尔兰……）
- 🌍 其他大陆法系国家（西班牙、意大利、荷兰、台湾……）
- 🌍 伊斯兰法系（沙特、伊朗、巴基斯坦、马来西亚、阿联酋、埃及……适用程度各国不同，须确认国家、地区与法院）
- 🌍 混合法系（南非、以色列、菲律宾、斯里兰卡、苏格兰、路易斯安那、魁北克……）

**新增你的国家：** 把 `jurisdictions/_template.md` 复制为 `jurisdictions/<国家代码>.md`，依据官方来源填满每一节（核实或标注未证实），再把该国加进上面的列表和 `SKILL.md` 的选择菜单。欢迎提交 Pull Request——一个 PR 一个国家，只认官方来源。

## 覆盖范围

**开箱即用：11 个国家/地区、20 本打法**，外加引用核查门（`playbooks/citation-verification.md`）——交付前逐条把法条、判例、期限对照官方来源核查，未核实的隔离标注；`evals/` 里有 10 个虚构回归测试案，改动后跑一遍防退化。

印度暂不覆盖：其法系复杂、各邦差异大、法院积案多，法治信誉评级不好，难以保证准确，持续维护成本较高。

| 文件 | 范围 |
|---|---|
| `jurisdictions/cn.md` | 中国（大陆） |
| `jurisdictions/us.md` | 美国（联邦 + 逐州注记） |
| `jurisdictions/uk.md` | 英国（以英格兰和威尔士为主） |
| `jurisdictions/eu.md` | 欧盟／《欧洲人权公约》框架 |
| `jurisdictions/jp.md` | 日本 |
| `jurisdictions/de.md` | Germany |
| `jurisdictions/fr.md` | France |
| `jurisdictions/kr.md` | South Korea |
| `jurisdictions/au.md` | Australia (federal + state/territory notes) |
| `jurisdictions/ca.md` | Canada (federal + province notes; Québec civil law) |
| `jurisdictions/br.md` | Brazil |
| `jurisdictions/common-law.md` | 英美法系通则（加拿大、澳大利亚、新西兰、新加坡、香港……） |
| `jurisdictions/civil-law.md` | 大陆法系通则（德国、法国、日本、韩国……） |
| `jurisdictions/islamic-law.md` | 伊斯兰法系通则（沙特、伊朗、巴基斯坦、马来西亚、阿联酋、埃及……） |
| `jurisdictions/mixed-law.md` | 混合法系通则（南非、以色列、菲律宾、斯里兰卡、苏格兰、路易斯安那、魁北克……） |
| `playbooks/goodman-playbook.md` | Goodman 手册——空子排查：九路排查、创造性论证、对手分析、灵敏度训练 |
| `playbooks/criminal-defense.md` | 刑事辩护流程 |
| `playbooks/traffic.md` | 交通拦停、罚单、酒驾、事故 |
| `playbooks/contract-dispute.md` | 合同与金钱纠纷 |
| `playbooks/negotiation.md` | 谈判与和解话术 |
| `playbooks/labor.md` | 劳动纠纷：欠薪、违法辞退、工伤、竞业限制、加班费 |
| `playbooks/family.md` | 离婚、财产分割、抚养权、人身保护令、婚前协议 |
| `playbooks/medical-dispute.md` | 医患纠纷双向：患者索赔与医方防守 |
| `playbooks/debt.md` | 债务追讨：借条瑕疵、诉讼时效、财产保全、执行 |
| `playbooks/consumer.md` | 消费维权：欺诈倍数赔偿、平台投诉、预付卡跑路 |
| `playbooks/administrative-penalty.md` | 行政处罚：听证、复议、诉讼、程序攻击 |
| `playbooks/landlord-tenant.md` | 房东租客：驱逐、押金、欠租、维修 |
| `playbooks/small-claims.md` | 小额诉讼：立案、证据、缺席判决、执行 |
| `playbooks/intellectual-property.md` | Intellectual property: trademark, copyright, patent, trade secrets |
| `playbooks/tax.md` | Tax disputes: audits, penalties, reconsideration, cross-border |
| `playbooks/immigration.md` | Immigration & visas: refusals, removal, asylum, work & family |
| `playbooks/bankruptcy.md` | Bankruptcy & insolvency: discharge, exemptions, clawback, creditor recovery |
| `playbooks/real-estate.md` | Real estate: purchase disputes, title, defects, foreclosure defence |
| `playbooks/corporate-equity.md` | Corporate & equity: shareholder disputes, director duties, exits |
| `playbooks/citation-verification.md` | 引用核查门：法条、判例、期限逐条对照官方来源核查，未核实的隔离标注 |
| `examples/cn-traffic-appeal.md` | 虚构示例：中国交通罚单申诉 |
| `examples/us-dui-first-offense.md` | 虚构示例：美国首次酒驾 |
| `examples/cn-loan-contract.md` | 虚构示例：中国民间借贷合同纠纷 |
| `examples/us-debt-collection.md` | 虚构示例：美国债务追讨应诉 |
| `evals/` | 10 个虚构回归测试案，附评分标准——每次改动后跑一遍 |

## 安装

这是一个 Agent Skill：一文件夹 Markdown，供你的智能体读取。无需 API 密钥、无需服务器、零依赖。按你的平台选一种：

### Claude Code

克隆到个人技能目录，然后重启 Claude Code（或新开一个会话）：

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git ~/.claude/skills/better-call-agent
```

之后直接问法律问题即可，话题匹配时 Claude 会自动加载这个技能。以后更新：`cd ~/.claude/skills/better-call-agent && git pull`。

### Cursor

把仓库克隆进你的项目，再加一条规则指向这个技能：

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git .better-call-agent
mkdir -p .muse/rules
```

新建 `.muse/rules/better-call-agent.mdc`，内容：

```markdown
---
description: Better Call Agent 律师技能，先选法域
alwaysApply: false
---

遇到任何法律问题，先读 `.better-call-agent/SKILL.md` 并照着做：
先问国家/法域，再只加载 `.better-call-agent/jurisdictions/` 里对应的文件，
和 `.better-call-agent/playbooks/` 里相关的打法手册。
```

### ChatGPT Codex

把仓库克隆进项目，再在项目的 `AGENTS.md` 里引用这个技能：

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git better-call-agent
```

在项目根目录的 `AGENTS.md` 里加一行：

```markdown
法律问题先读 `better-call-agent/SKILL.md` 并照着做：先确认国家/法域，再只加载 `better-call-agent/jurisdictions/` 里对应的文件和 `better-call-agent/playbooks/` 里相关的打法手册。
```

临时用一次的话，直接对 Codex 说：「读 `better-call-agent/SKILL.md`，这个案子你就按那个律师来。」

### Muse / 其他智能体

不用装。下载或克隆仓库，把 `SKILL.md` 加上你需要的那一份法域文件和打法手册喂给智能体，然后说：「按这个技能来。我的国家是___。我的案子是：___」

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git
```

任何能读 Markdown 的智能体（Muse、Codex、Cursor、OpenClaw，或能上传文件的普通聊天窗口）都能用。

## 怎么用

就像在街边律所跟律师说话一样描述问题：

> "I got pulled over last night in Texas, blew 0.09, first offense. What do I do?"
>
> 「我在北京开车被拍超速 30%，说要扣分罚款，怎么申诉？」

智能体应当：先问清缺失的事实，识别法域，然后依次给出定性、程序／证据角度、话术、风险和期限。

## 免责声明

本项目仅提供一般法律信息和准备方面的帮助。它不构成法律意见，不建立律师—客户关系；法律会变化，也因地而异。每条法条、期限和立案规则都请对照官方来源核实，并就你的具体情况咨询相关法域的执业律师。

## 许可证

MIT——见 `LICENSE`。
