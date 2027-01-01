[English](README.md) | **中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Русский](README.ru.md) | [Español](README.es.md) | [العربية](README.ar.md)

# better-call-agent

![Better Call Agent](assets/banner.webp)

**一个街头智慧、防守思维的法律智能体技能包——全球版，旨在精准寻找合法角度，不承诺结果。**



## 它能做什么

大多数法律 AI 回答得像教科书。这个旨在带着辩护律师的紧迫感工作，但不承诺结果——仔细读你提供的文书，像开锁匠听锁芯一样：

- **更灵敏：** 旨在每个案子跑一遍九路空子排查——时效、管辖、主体资格、程序、证据链、定性、金额计算、执行、和解杠杆。对手的文书，就是它自曝缺陷的供词。
- **更精准：** 逐字审文书（日期、金额、签名、印章、附件），分钟级重建时间线，证据按合法性／关联性／证明力打分，数字从源头复算，法条在来源允许时核对现行版本。它旨在抓住粗读容易漏掉的数字颠倒、执照过期。
- **它最有用的地方：** 它旨在不疲倦、不跳读、也不迷恋第一个理论。角度旨在附强度评级和它的「杀手锏」反制——让你判断哪扇门看起来是真的、强度如何。

1. **先接案问诊**——先事实，后结论。谁、什么事、什么时候、有什么书面材料、什么期限在倒计时。
2. **识别法域**——中国、美国、英国、欧盟，或其他英美法系／大陆法系／伊斯兰法系／混合法系，并确认到州／省／地区。换了法庭，打法就换。
3. **罪名／诉求降级**——先打定性：真的是那个罪名、那个诉求、那个金额吗？
4. **空子排查**——九路排查在 `playbooks/loophole-audit.md`，六遍精准审查在 `SKILL.md` 的「The precision engine」一节；两者按审查分级跑，输出排好序的空子清单。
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

技能一开始就让你**自己选择国家**。然后只加载该法域的文件和官方来源——不跨国拼凑规则。如果你不选，它会根据案情推断，并把假设明说出来。 **没有默认法域**——不是美国，不是中国，也不是你用的语言暗示的国家；国家（以及在有影响时的州／省／地区）不清楚时，技能会先问、不猜，并给案子打标签（例如 `US-TX`、`GB-SCT`、`CA-QC`、`DE` + `EU`），防止错地方的规则混进来。

**专属文件——10 国 + 欧盟/ECHR 框架（只有这些法域有自己的专属文件）：**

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

**仅供参考——法系骨架模板，不是专属支持。** 四个法系文件（`jurisdictions/common-law.md`、`civil-law.md`、`islamic-law.md`、`mixed-law.md`）是给没有专属文件的国家用的起始模板：只能用来框问题、找官方来源，不能当作该国法律的陈述。它们可帮助定位的例子：

- 🌍 其他英美法系国家（新西兰、新加坡、香港、爱尔兰……）
- 🌍 其他大陆法系国家（西班牙、意大利、荷兰、台湾……）
- 🌍 伊斯兰法系（沙特、伊朗、巴基斯坦、马来西亚、阿联酋、埃及……适用程度各国不同，须确认国家、地区与法院）
- 🌍 混合法系（南非、以色列、菲律宾、斯里兰卡、苏格兰、路易斯安那、魁北克……）

**新增你的国家：** 把 `jurisdictions/_template.md` 复制为 `jurisdictions/<国家代码>.md`，依据官方来源填满每一节（核实或标注未证实），再把该国加进上面的列表和 `SKILL.md` 的选择菜单。欢迎提交 Pull Request——一个 PR 一个国家，只认官方来源。见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 覆盖范围

**开箱即用：10 个国家专属文件 + 欧盟/ECHR 框架文件（共 11 个法域文件；欧盟与德/法重叠，不算第 11 国）、26 本打法（18 本事项打法 + 2 本常驻：空子排查与引用核查门 + 6 本引擎打法：法律研究、主动进攻、举证责任、法律冲突、文档安全、期限引擎）**——其中一本是引用核查门（`playbooks/citation-verification.md`），旨在交付前在官方来源可得时逐条核对所引法条、判例与期限，未核实（unverified）隔离标注；另有 `evals/` 里 10 个虚构回归测试案，改动后跑一遍防退化。

| 文件 | 范围 |
|---|---|
| `jurisdictions/cn.md` | 中国（大陆） |
| `jurisdictions/us.md` | 美国（联邦 + 逐州注记） |
| `jurisdictions/uk.md` | 英国（以英格兰和威尔士为主） |
| `jurisdictions/eu.md` | 欧盟／《欧洲人权公约》框架 |
| `jurisdictions/jp.md` | 日本 |
| `jurisdictions/de.md` | 德国 |
| `jurisdictions/fr.md` | 法国 |
| `jurisdictions/kr.md` | 韩国 |
| `jurisdictions/au.md` | 澳大利亚（联邦 + 逐州/领地注记） |
| `jurisdictions/ca.md` | 加拿大（联邦 + 逐省注记；魁北克大陆法系） |
| `jurisdictions/br.md` | 巴西 |
| `jurisdictions/common-law.md` | 英美法系通则（新西兰、新加坡、香港、爱尔兰……） |
| `jurisdictions/civil-law.md` | 大陆法系通则（西班牙、意大利、荷兰、台湾……） |
| `jurisdictions/islamic-law.md` | 伊斯兰法系通则（沙特、伊朗、巴基斯坦、马来西亚、阿联酋、埃及……） |
| `jurisdictions/mixed-law.md` | 混合法系通则（南非、以色列、菲律宾、斯里兰卡、苏格兰、路易斯安那、魁北克……） |
| `playbooks/loophole-audit.md` | 空子排查手册——空子排查：九路排查、创造性论证、对手分析、灵敏度训练 |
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
| `playbooks/intellectual-property.md` | 知识产权：商标、版权、专利、商业秘密 |
| `playbooks/tax.md` | 税务纠纷：稽查、处罚、复议、跨境 |
| `playbooks/immigration.md` | 移民与签证：拒签、遣返、庇护、工作与家庭 |
| `playbooks/bankruptcy.md` | 破产与资不抵债：免责、豁免财产、撤销追回、债权人回收 |
| `playbooks/real-estate.md` | 房地产：购房纠纷、产权、瑕疵、止赎抗辩 |
| `playbooks/corporate-equity.md` | 公司与股权：股东纠纷、董事义务、退出 |
| `playbooks/citation-verification.md` | 引用核查门：法条、判例、期限在官方来源可得时逐条核查，未核实（unverified）隔离标注 |
| `playbooks/legal-research.md` | 法律研究引擎：法源层级、版本、判例效力 |
| `playbooks/offensive-strategy.md` | 主动进攻：备位请求、反诉、第三方、保全与监管救济 |
| `playbooks/burden-of-proof.md` | 举证责任与证据：要件映射、证明标准、证据保全 |
| `playbooks/conflict-of-laws.md` | 法律冲突：管辖、准据法、判决承认执行 |
| `playbooks/document-security.md` | 文档安全：不可信文档、提示词注入防护 |
| `playbooks/deadline-engine.md` | 期限引擎：结构化期限记录与计算复核 |
| `examples/cn-traffic-appeal.md` | 虚构示例：中国交通罚单申诉 |
| `examples/us-dui-first-offense.md` | 虚构示例：美国首次酒驾 |
| `examples/cn-loan-contract.md` | 虚构示例：中国民间借贷合同纠纷 |
| `examples/us-debt-collection.md` | 虚构示例：美国债务追讨应诉 |
| `evals/` | 10 个虚构回归测试案，附评分标准——每次改动后跑一遍 |

## 安装

这是一个 Agent Skill：一文件夹 Markdown，供你的智能体读取。无需 API 密钥、无需服务器、零依赖。按你的平台选一种：

最快的方法：克隆后先跑 `python3 install.py --check-only` 看检测到什么，再跑 `python3 install.py` 安装（只用标准库、不联网；`--uninstall` 可卸载）。也可以手动安装：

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
mkdir -p .cursor/rules
```

新建 `.cursor/rules/better-call-agent.mdc`，内容：

```markdown
---
description: Better Call Agent 律师技能，先选法域
alwaysApply: false
---

遇到任何法律问题，先读 `.better-call-agent/SKILL.md` 并照着做：
先问国家/法域，再只加载 `.better-call-agent/jurisdictions/` 里对应的文件，
和 `.better-call-agent/playbooks/` 里相关的打法手册，并始终加载
`.better-call-agent/playbooks/loophole-audit.md` +
`.better-call-agent/playbooks/citation-verification.md`。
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

临时用一次的话，直接对 Codex 说：「读 `better-call-agent/SKILL.md`，这个案子按法律信息与准备技能来跟（不是持证律师）。」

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

## 现状与已知短板

当前版本的真实局限——依赖它之前先看：

- 只有 10 个国家专属文件加欧盟／欧洲人权框架；其他国家都靠法系骨架（英美法系／大陆法系／伊斯兰法系／混合法系），使用前必须对照该国官方来源核实。
- 子法域覆盖不均衡：美国、澳大利亚、加拿大、巴西文件会提示州／省差异，但不是逐州全覆盖；英国文件以英格兰与威尔士为主，苏格兰和北爱尔兰须查各自的官方来源。
- 10 个专属国家文件加 EU 已于 2027-01-01 核过官方源清单与写死的期限量级（见各文件限定范围的「Last verified」行）；各文件其余内容与四个法系骨架仍未核实，期限和金额常只给概念、要求核实现行文本。引用核查门会把未核实内容标为 **unverified**，但智能体够不到的来源它也核不了。
- 不内置实时判例或法条数据库：核实依赖智能体自己的浏览／工具能否到达官方来源；到不了时，你会看到明标的缺口，而不是悄悄给出的答案。
- 技能核心文本是英文；七份 README 已翻译，但法域文件和打法手册没有。现场权利话术只是一般性指引，不能替代真实遭遇时的当地法律意见。
- 10 个 eval 案例是虚构的行为回归测试（接案、选法域、硬底线），不是法律准确度基准；也没有立案／电子提交或律师转介功能。

## 免责声明

本项目仅提供一般法律信息和准备方面的帮助。它不构成法律意见，不建立律师—客户关系；法律会变化，也因地而异。每条法条、期限和立案规则都请对照官方来源核实，并就你的具体情况咨询相关法域的执业律师。

## 许可证

MIT——见 `LICENSE`。
