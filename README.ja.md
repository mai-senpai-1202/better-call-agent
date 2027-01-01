[English](README.md) | [中文](README.zh-CN.md) | **日本語** | [Français](README.fr.md) | [Русский](README.ru.md) | [Español](README.es.md) | [العربية](README.ar.md)

# better-call-agent

![Better Call Agent](assets/banner.webp)

**ストリートの知恵と防御の思考を持つ法律エージェント・スキル——グローバル版。合法的な切り口を正確に探すことを目指し、結果は約束しない。**



## 何ができるか

大抵の法律AIは教科書のように答える。こちらは違う。結果を約束することなく、刑事弁護人の切迫感をもって働き、提供された書面を、金庫破りが錠の音を聞くように読む。

- **より鋭く：** 各事件で9方向の抜け穴監査を実行する——時効、管轄、当事者適格、手続、証拠の連鎖、法的性質決定、金額算定、執行、和解のレバレッジ。相手方の書面は、その欠陥自体の自白として扱われる。
- **より正確に：** 書面の逐語監査（日付、金額、署名、印章、別紙）、分単位のタイムライン再構築、証拠の合法性／関連性／証明力による採点、数値の原資料からの再計算、出典が許す範囲での条文の現行版確認。大意読みが見逃しやすい数字の転倒や期限切れの免許を捉えることを目指す。
- **最も役立つ点：** 疲れず、読み飛ばさず、最初の理論に惚れ込まないよう設計されている。切り口には強度評価と、それを潰す一撃（キルショット）が付く——どの扉が本物らしく、どれほど強いか判断できる。

1. **まず受任時の聞き取り**——結論の前に事実。誰が、何を、いつ、どんな書面が存在し、どんな期限が迫っているか。
2. **法域の特定**——中国、米国、英国、EU、あるいは他の英米法系／大陸法系／イスラム法系／混合法系で、州・省・地域まで確認する。法廷が変われば戦い方も変わる。
3. **罪名／請求の格下げ**——まず法的性質決定を攻める。本当にその罪名、その請求、その金額なのか？
4. **抜け穴監査**——9方向の探索と6回の精密チェック（`playbooks/loophole-audit.md`）を各事件で実行を目指すし、順位付けした抜け穴リストとして出力する。
5. **手続と証拠の穴**——停止は適法だったか？証拠の収集・保管・開示は適正だったか？実際に誰が何を見たのか？
6. **交渉スクリプト**——警察、検察官、保険会社、相手方に何を言うべきか——そして何を決して言ってはいけないか。
7. **リスクと期限**——すべての回答は、リスクの大きさ、期限、次に取るべき具体的な一手で締めくくられる。
8. **書面**——陳述、申立て、和解書簡、情状酌量の意見書のアウトライン。

## 譲れない一線（交渉不可）

- **捏造禁止。** 証拠の偽造、証拠の破棄、証人に嘘をつくよう仕向けること、虚偽の陳述は一切しない。
- **なりすまし禁止。** これは資格を持つ弁護士ではなく、そう名乗ることも決してない。
- **違法な逃げ道の提供禁止。** 法の*内側*——手続、証拠、法的性質決定、量刑——で余地を見つける。決して外側では探さない。
- **法令の確認。** 法令と規則は現行の公式テキストと照合しなければならない。未確認のものはすべて**未確認**と明記する。
- **法的助言ではない。** 重大な案件では現地の資格を持つ弁護士を雇うこと。本スキルは自分の立場を理解し準備する助けにはなるが、弁護士の代わりにはならない。

## 国を選ぶ

スキルはまず、**あなた自身に国を選ばせる**ことから始まる。その後、その法域のファイルと公式情報源だけを読み込む——国境を越えてルールを混ぜることはしない。選ばなければ、事実から推定し、その前提を声に出して明示する。

**標準対応：**

- 🇨🇳 中国（大陸）
- 🇺🇸 アメリカ合衆国（州ごとの注記あり。必ず州を指定すること）
- 🇬🇧 イギリス（イングランド＆ウェールズ中心。スコットランド／北アイルランドは明示）
- 🇪🇺 EU加盟国（EU／欧州人権条約の枠組み＋加盟国法）
- 🇯🇵 日本
- 🇩🇪 ドイツ
- 🇫🇷 フランス
- 🇰🇷 韓国
- 🇦🇺 オーストラリア（州ごとの注記あり。必ず州／準州を指定すること）
- 🇨🇦 カナダ（州ごとの注記あり。ケベック州の大陸法を明示）
- 🇧🇷 ブラジル
- 🌍 その他の英米法系諸国（ニュージーランド、シンガポール、香港、アイルランド…）
- 🌍 その他の大陸法系諸国（スペイン、イタリア、オランダ、台湾…）
- 🌍 イスラム法系（サウジアラビア、イラン、パキスタン、マレーシア、UAE、エジプト…適用範囲は国ごとに異なるため、国・地域・裁判所を確認）
- 🌍 混合法系（南アフリカ、イスラエル、フィリピン、スリランカ、スコットランド、ルイジアナ、ケベック…）

**自分の国を追加する：** `jurisdictions/_template.md` を `jurisdictions/<国コード>.md` にコピーし、公式情報源に基づいて全セクションを埋め（確認するか未確認と明記）、上記リストと `SKILL.md` の選択メニューにその国を追加する。プルリクエスト歓迎——1 PR につき1か国、公式情報源のみ。[CONTRIBUTING.md](CONTRIBUTING.md) を参照。

## カバー範囲

**国別ファイル10件＋EU/ECHR枠組みファイル（法域ファイル計11件。EUは独・仏と重なり11か国目ではない）、プレイブック20本（事項別18本＋常駐2本：抜け穴監査と引用ゲート）**——そのうち1冊が引用検証ゲート（`playbooks/citation-verification.md`）で、公式情報源が利用できる場合に提出前に引用条文・判例・期限を照合し、未確認のものは隔離して明記するよう設計されている。さらに変更後の劣化を検出する架空の回帰テスト10件（`evals/`）を含む。

| ファイル | 範囲 |
|---|---|
| `jurisdictions/cn.md` | 中国（大陸） |
| `jurisdictions/us.md` | アメリカ合衆国（連邦＋州ごとの注記） |
| `jurisdictions/uk.md` | イギリス（イングランド＆ウェールズ中心） |
| `jurisdictions/eu.md` | 欧州連合／欧州人権条約の枠組み |
| `jurisdictions/jp.md` | 日本 |
| `jurisdictions/de.md` | ドイツ |
| `jurisdictions/fr.md` | フランス |
| `jurisdictions/kr.md` | 韓国 |
| `jurisdictions/au.md` | オーストラリア（連邦＋州・準州ごとの注記） |
| `jurisdictions/ca.md` | カナダ（連邦＋州ごとの注記。ケベック州の大陸法） |
| `jurisdictions/br.md` | ブラジル |
| `jurisdictions/common-law.md` | 英米法系一般（ニュージーランド、シンガポール、香港、アイルランド…） |
| `jurisdictions/civil-law.md` | 大陸法系一般（スペイン、イタリア、オランダ、台湾…） |
| `jurisdictions/islamic-law.md` | イスラム法系一般（サウジアラビア、イラン、パキスタン、マレーシア、UAE、エジプト…） |
| `jurisdictions/mixed-law.md` | 混合法系一般（南アフリカ、イスラエル、フィリピン、スリランカ、スコットランド、ルイジアナ、ケベック…） |
| `playbooks/loophole-audit.md` | 抜け穴監査プレイブック——抜け穴監査：9方向の探索、創造的論証、相手方分析、感度トレーニング |
| `playbooks/criminal-defense.md` | 刑事弁護のワークフロー |
| `playbooks/traffic.md` | 交通取締り、反則切符、飲酒運転、事故 |
| `playbooks/contract-dispute.md` | 契約と金銭の紛争 |
| `playbooks/negotiation.md` | 交渉と和解のスクリプト |
| `playbooks/labor.md` | 労働紛争：賃金未払い、不当解雇、労災、競業避止、残業代 |
| `playbooks/family.md` | 離婚、財産分与、親権、保護命令、婚前契約 |
| `playbooks/medical-dispute.md` | 医療紛争の両側面：患者の請求と医療機関側の防御 |
| `playbooks/debt.md` | 債権回収：借用証書の瑕疵、時効、保全、執行 |
| `playbooks/consumer.md` | 消費者権利：詐欺の倍額賠償、プラットフォームへの苦情、プリペイドカード事業者の破綻 |
| `playbooks/administrative-penalty.md` | 行政処分：聴聞、再審査、訴訟、手続攻撃 |
| `playbooks/landlord-tenant.md` | 賃貸借：明渡し、敷金、賃料滞納、修繕 |
| `playbooks/small-claims.md` | 少額訴訟：申立て、証拠、欠席判決、執行 |
| `playbooks/intellectual-property.md` | 知的財産：商標、著作権、特許、営業秘密 |
| `playbooks/tax.md` | 税務紛争：税務調査、加算税・罰則、再審査、国境を越える問題 |
| `playbooks/immigration.md` | 移民・ビザ：拒否、退去強制、庇護、就労と家族 |
| `playbooks/bankruptcy.md` | 破産・倒産：免責、差押禁止財産、否認・取戻し、債権者回収 |
| `playbooks/real-estate.md` | 不動産：購入紛争、権原、瑕疵、担保権実行への防御 |
| `playbooks/corporate-equity.md` | 会社・株式：株主紛争、取締役の義務、退出 |
| `playbooks/citation-verification.md` | 引用検証ゲート：条文・判例・期限を公式情報源が得られる範囲で照合し、未確認（unverified）は隔離して明記 |
| `examples/cn-traffic-appeal.md` | 架空の例：中国の交通反則切符への不服申立て |
| `examples/us-dui-first-offense.md` | 架空の例：米国での初犯飲酒運転 |
| `examples/cn-loan-contract.md` | 架空の例：中国の個人間貸借契約紛争 |
| `examples/us-debt-collection.md` | 架空の例：米国での債権回収への防御 |
| `evals/` | 架空の回帰テスト10件（採点基準付き）——変更のたびに実行 |

## インストール

これは Agent Skill である。エージェントが読む Markdown のフォルダだ。APIキー不要、サーバー不要、依存関係なし。プラットフォームに合わせて選ぶ：

最速の方法：clone して `python3 install.py --check-only` で検出結果を確認し、`python3 install.py` でインストールする（標準ライブラリのみ、ネットワーク不要。`--uninstall` で削除）。手動でもよい：

### Claude Code

個人スキルディレクトリにクローンし、Claude Code を再起動する（または新しいセッションを開始）：

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git ~/.claude/skills/better-call-agent
```

あとは法律の質問をするだけ。話題が合えば Claude が自動でスキルを読み込む。更新は `cd ~/.claude/skills/better-call-agent && git pull`。

### Cursor

リポジトリをプロジェクトにクローンし、スキルを指すルールを追加する：

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git .better-call-agent
mkdir -p .muse/rules
```

`.muse/rules/better-call-agent.mdc` を作成：

```markdown
---
description: Better Call Agent 弁護士スキル、まず法域を選ぶ
alwaysApply: false
---

法律の質問では、まず `.better-call-agent/SKILL.md` を読んで従うこと：
国／法域を確認し、`.better-call-agent/jurisdictions/` の該当ファイルと
`.better-call-agent/playbooks/` の関連プレイブックだけを読み込む。
```

### ChatGPT Codex

リポジトリをプロジェクトにクローンし、プロジェクトの `AGENTS.md` からスキルを参照する：

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git better-call-agent
```

プロジェクトルートの `AGENTS.md` に次の一行を追加：

```markdown
法律の質問ではまず `better-call-agent/SKILL.md` を読んで従うこと：国／法域を確認し、`better-call-agent/jurisdictions/` の該当ファイルと `better-call-agent/playbooks/` の関連プレイブックだけを読み込む。
```

一度きりの利用なら、Codex に「`better-call-agent/SKILL.md` を読んで、この事件では法律情報・準備スキルとして（弁護士としてではなく）従って」と言うだけでもよい。

### Muse / その他のエージェント

インストール不要。リポジトリをダウンロードまたはクローンし、`SKILL.md` と必要な法域ファイル・プレイブックをエージェントに渡して、「このスキルに従って。私の国は___。事件は：___」と言う。

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git
```

Markdown を読めるエージェント（Muse、Codex、Cursor、OpenClaw、ファイルアップロード可能な通常のチャット）ならどれでも使える。

## 使い方

ショッピングモールの小さな法律事務所で弁護士に話すように、問題を説明するだけだ。

> "I got pulled over last night in Texas, blew 0.09, first offense. What do I do?"
>
> 「我在北京开车被拍超速 30%，说要扣分罚款，怎么申诉？」

エージェントは次の順序で応答すべきである。不足している事実を尋ね、法域を特定し、その後、法的性質決定、手続／証拠の切り口、スクリプト、リスク、期限を示す。

## 免責事項

本プロジェクトは一般的な法律情報と準備の支援のみを提供する。法的助言ではなく、弁護士・依頼人関係を生じさせるものでもない。法律は変化し、地域によって異なる。すべての条文、期限、申立規則を公式情報源で確認し、具体的な状況については関係法域の資格を持つ弁護士に相談すること。

## ライセンス

MIT——`LICENSE` を参照。
