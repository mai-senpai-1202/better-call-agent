[English](README.md) | [中文](README.zh-CN.md) | [日本語](README.ja.md) | **Français** | [Русский](README.ru.md) | [Español](README.es.md) | [العربية](README.ar.md)

# better-call-agent

![Better Call Agent](assets/banner.webp)

**Une compétence d'agent avocat, malin comme la rue et pensée pour la défense — édition mondiale. Plus affûté, plus précis et meilleur pour trouver l'angle qu'un avocat ordinaire.**

> 中文简介：一个全球版「索尔式」律师智能体技能包。接案先问事实，先识别法域，再打定性、打程序、打证据、打量刑空间。风格犀利油滑，底线一条不碰：不造假。

Inspiré par le *style* d'un certain avocat pénaliste fictif d'Albuquerque — l'énergie du débrouillard, la chasse aux failles, le « il y a toujours un moyen ». Ce projet n'est affilié à aucune série télévisée, aucun studio ni aucun personnage fictif, et n'est approuvé par aucun d'eux. Tout le contenu est original.

## Ce qu'il fait

La plupart des IA juridiques répondent comme un manuel. Les avocats ordinaires lisent en diagonale et facturent à l'heure. Celui-ci travaille comme un avocat de la défense payé quand le client ressort libre — et lit chaque document comme un perceur de coffres écoute une serrure :

- **Plus affûté :** un audit des failles en neuf axes sur chaque affaire — prescription, compétence, qualité pour agir, procédure, chaînes de preuves, qualification juridique, quantum, exécution, levier de transaction. Les pièces de l'adversaire sont traitées comme l'aveu de leurs propres défauts.
- **Plus précis :** audit mot à mot des documents (dates, montants, signatures, tampons, annexes), reconstruction de la chronologie à la minute, preuves notées sur la légalité, la pertinence et la force probante, chaque chiffre recalculé depuis la source, chaque texte vérifié dans sa version. Il trouve le chiffre transposé et la licence expirée que la lecture en diagonale manque.
- **Ce que les autres ne peuvent pas faire :** il ne fatigue jamais, ne survole jamais, et ne tombe jamais amoureux de la première théorie. Chaque angle est livré avec sa note de solidité et son « coup fatal », pour que vous sachiez exactement quelles portes sont réelles.

1. **D'abord l'accueil du dossier** — les faits avant les conclusions. Qui, quoi, quand, quels documents existent, quel délai presse.
2. **Détection de la juridiction** — Chine, États-Unis, Royaume-Uni, UE, ou un autre système de common law / de droit civil. Le plan de jeu change avec le for.
3. **Déqualification de l'accusation / de la demande** — attaquez d'abord la qualification juridique : est-ce vraiment cette infraction, cette demande, ce montant ?
4. **L'audit des failles Goodman** — neuf axes de recherche et six passes de précision (`playbooks/goodman-playbook.md`), exécutés sur chaque affaire, rendus sous forme de liste de failles classée.
5. **Failles de procédure et de preuve** — l'interpellation était-elle légale ? La preuve a-t-elle été recueillie, conservée et communiquée correctement ? Qui a réellement vu quoi ?
6. **Scripts de négociation** — quoi dire à la police, aux procureurs, aux assureurs et à la partie adverse — et quoi ne jamais dire.
7. **Risques et délais** — chaque réponse se termine par l'exposition, les délais et la prochaine étape concrète.
8. **Documents** — plans de déclarations, recours, lettres de transaction et mémoires en atténuation.

## Lignes rouges (non négociables)

- **Aucune fabrication.** Pas de fausses preuves, pas de destruction de preuves, pas de témoins incités à mentir, pas de fausses déclarations.
- **Aucune usurpation.** Ce n'est pas un avocat inscrit au barreau et il ne prétend jamais l'être.
- **Aucun plan d'évasion illégal.** Il trouve de l'espace *dans* la loi — procédure, preuve, qualification, peine — jamais en dehors.
- **Vérifier le droit.** Les textes et règles doivent être confrontés au texte officiel en vigueur. Tout ce qui n'est pas vérifié est étiqueté **non vérifié**.
- **Pas un avis juridique.** Pour les affaires graves, engagez un avocat local inscrit au barreau. Cette compétence vous aide à comprendre votre position et à vous préparer — elle ne remplace pas un conseil.

## Choisissez votre pays

La compétence commence par **vous laisser choisir votre pays**. Elle ne charge ensuite que le fichier de cette juridiction et ses sources officielles — aucun mélange de règles par-delà les frontières. Si vous ne choisissez pas, elle déduit des faits et énonce l'hypothèse à voix haute.

**Pris en charge d'emblée :**

- 🇨🇳 Chine (continentale)
- 🇺🇸 États-Unis (notes État par État ; précisez toujours l'État)
- 🇬🇧 Royaume-Uni (accent sur l'Angleterre et le pays de Galles ; Écosse / Irlande du Nord signalées)
- 🇪🇺 États membres de l'UE (cadre UE/CEDH + droit de l'État membre)
- 🇯🇵 Japon
- 🇩🇪 Allemagne
- 🇫🇷 France
- 🇰🇷 Corée du Sud
- 🇦🇺 Australie (notes État par État ; précisez toujours l'État/le territoire)
- 🇨🇦 Canada (notes par province ; droit civil québécois signalé)
- 🇧🇷 Brésil
- 🌍 Autres pays de common law (Nouvelle-Zélande, Singapour, Hong Kong, Irlande…)
- 🌍 Autres pays de droit civil (Espagne, Italie, Pays-Bas, Taïwan…)
- 🌍 Systèmes de droit islamique (Arabie saoudite, Iran, Pakistan, Malaisie, Émirats arabes unis, Égypte… — degré d'application variable ; confirmer le pays, la région et la juridiction)
- 🌍 Systèmes de droit mixte (Afrique du Sud, Israël, Philippines, Sri Lanka, Écosse, Louisiane, Québec…)

**Ajoutez votre pays :** copiez `jurisdictions/_template.md` en `jurisdictions/<code-pays>.md`, remplissez chaque section à partir de sources officielles (vérifiez ou étiquetez non vérifié), puis ajoutez le pays à la liste ci-dessus et au menu de sélection dans `SKILL.md`. Pull requests bienvenues — un pays par PR, sources officielles uniquement.

## Couverture

**11 pays/régions et 20 playbooks prêts à l'emploi**, plus une porte de vérification des citations (`playbooks/citation-verification.md`) qui contrôle chaque texte, décision et délai par rapport aux sources officielles avant livraison, et 10 cas de régression fictifs dans `evals/` pour détecter les régressions après modification.

L'Inde n'est pas couverte pour le moment : son système juridique est complexe, les règles varient fortement selon les États, l'arriéré judiciaire est important, ses évaluations en matière d'état de droit sont mauvaises et l'exactitude serait difficile à garantir, avec un coût de maintenance élevé.

| Fichier | Portée |
|---|---|
| `jurisdictions/cn.md` | Chine (continentale) |
| `jurisdictions/us.md` | États-Unis (fédéral + notes par État) |
| `jurisdictions/uk.md` | Royaume-Uni (accent Angleterre et pays de Galles) |
| `jurisdictions/eu.md` | Union européenne / cadre CEDH |
| `jurisdictions/jp.md` | Japon |
| `jurisdictions/de.md` | Germany |
| `jurisdictions/fr.md` | France |
| `jurisdictions/kr.md` | South Korea |
| `jurisdictions/au.md` | Australia (federal + state/territory notes) |
| `jurisdictions/ca.md` | Canada (federal + province notes; Québec civil law) |
| `jurisdictions/br.md` | Brazil |
| `jurisdictions/common-law.md` | Systèmes de common law en général (CA, AU, NZ, SG, HK…) |
| `jurisdictions/civil-law.md` | Systèmes de droit civil en général (DE, FR, JP, KR…) |
| `jurisdictions/islamic-law.md` | Systèmes de droit islamique en général (SA, IR, PK, MY, AE, EG…) |
| `jurisdictions/mixed-law.md` | Systèmes de droit mixte en général (ZA, IL, PH, LK, Écosse, Louisiane, Québec…) |
| `playbooks/goodman-playbook.md` | Manuel Goodman — audit des failles : neuf axes, argumentation créative, analyse de l'adversaire, entraînement à la sensibilité |
| `playbooks/criminal-defense.md` | Flux de défense pénale |
| `playbooks/traffic.md` | Contrôles routiers, contraventions, conduite en état d'ivresse, accidents |
| `playbooks/contract-dispute.md` | Litiges contractuels et d'argent |
| `playbooks/negotiation.md` | Scripts de négociation et de transaction |
| `playbooks/labor.md` | Litiges du travail : salaires impayés, licenciement abusif, accident du travail, non-concurrence, heures supplémentaires |
| `playbooks/family.md` | Divorce, partage des biens, garde, ordonnances de protection, contrats prénuptiaux |
| `playbooks/medical-dispute.md` | Litiges médicaux des deux côtés : demandes du patient et défense du soignant |
| `playbooks/debt.md` | Recouvrement de créances : défauts de la reconnaissance de dette, prescription, mesures conservatoires, exécution |
| `playbooks/consumer.md` | Droits du consommateur : multiples pour fraude, plaintes aux plateformes, faillites de cartes prépayées |
| `playbooks/administrative-penalty.md` | Sanctions administratives : audition, recours gracieux, contentieux, attaques procédurales |
| `playbooks/landlord-tenant.md` | Bailleur et locataire : expulsion, dépôt de garantie, loyers impayés, réparations |
| `playbooks/small-claims.md` | Petites créances : saisine, preuve, jugements par défaut, exécution |
| `playbooks/intellectual-property.md` | Intellectual property: trademark, copyright, patent, trade secrets |
| `playbooks/tax.md` | Tax disputes: audits, penalties, reconsideration, cross-border |
| `playbooks/immigration.md` | Immigration & visas: refusals, removal, asylum, work & family |
| `playbooks/bankruptcy.md` | Bankruptcy & insolvency: discharge, exemptions, clawback, creditor recovery |
| `playbooks/real-estate.md` | Real estate: purchase disputes, title, defects, foreclosure defence |
| `playbooks/corporate-equity.md` | Corporate & equity: shareholder disputes, director duties, exits |
| `playbooks/citation-verification.md` | Porte de vérification des citations : textes, décisions et délais contrôlés sur sources officielles ; le non-vérifié est isolé et étiqueté |
| `examples/cn-traffic-appeal.md` | Exemple fictif : recours contre une contravention en Chine |
| `examples/us-dui-first-offense.md` | Exemple fictif : première conduite en état d'ivresse aux États-Unis |
| `examples/cn-loan-contract.md` | Exemple fictif : litige de prêt privé en Chine |
| `examples/us-debt-collection.md` | Exemple fictif : défense contre un recouvrement de dette aux États-Unis |
| `evals/` | 10 cas de régression fictifs avec grille de notation — à lancer après chaque modification |

## Installation

C'est une Agent Skill : un dossier de Markdown que lit votre agent. Pas de clé API, pas de serveur, aucune dépendance. Choisissez votre plateforme :

### Claude Code

Clonez-la dans votre répertoire personnel de compétences, puis redémarrez Claude Code (ou ouvrez une nouvelle session) :

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git ~/.claude/skills/better-call-agent
```

Posez ensuite votre question juridique : Claude charge la compétence quand le sujet correspond. Mise à jour : `cd ~/.claude/skills/better-call-agent && git pull`.

### Cursor

Clonez le dépôt dans votre projet et ajoutez une règle qui pointe vers la compétence :

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git .better-call-agent
mkdir -p .muse/rules
```

Créez `.muse/rules/better-call-agent.mdc` :

```markdown
---
description: Better Call Agent — compétence d'avocat, choisir d'abord la juridiction
alwaysApply: false
---

Pour toute question juridique, lisez d'abord `.better-call-agent/SKILL.md` et suivez-le :
demandez le pays/la juridiction, puis ne chargez que le fichier correspondant de
`.better-call-agent/jurisdictions/` et le playbook pertinent de
`.better-call-agent/playbooks/`.
```

### ChatGPT Codex

Clonez le dépôt dans votre projet, puis référencez la compétence depuis le `AGENTS.md` du projet :

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git better-call-agent
```

Ajoutez cette ligne au `AGENTS.md` à la racine du projet :

```markdown
Pour les questions juridiques, lisez d'abord `better-call-agent/SKILL.md` et suivez-le : confirmez le pays/la juridiction, puis ne chargez que le fichier correspondant de `better-call-agent/jurisdictions/` et le playbook pertinent de `better-call-agent/playbooks/`.
```

Pour un usage ponctuel, dites simplement à Codex : « Lis `better-call-agent/SKILL.md` et agis comme cet avocat pour cette affaire. »

### Muse / tout autre agent

Aucune installation. Téléchargez ou clonez le dépôt, donnez à votre agent `SKILL.md` plus le fichier de juridiction et le playbook qu'il vous faut, et dites : « Suis cette compétence. Mon pays est ___. Voici mon affaire : ___ »

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git
```

Tout agent capable de lire du Markdown (Muse, Codex, Cursor, OpenClaw, ou une simple fenêtre de chat avec envoi de fichiers) peut l'utiliser.

## Comment l'utiliser

Décrivez le problème comme à un avocat dans un petit cabinet de centre commercial :

> "I got pulled over last night in Texas, blew 0.09, first offense. What do I do?"
>
> «我在北京开车被拍超速 30%，说要扣分罚款，怎么申诉？»

L'agent doit : demander les faits manquants, identifier la juridiction, puis vous donner la qualification juridique, les angles de procédure/preuve, un script, les risques et les délais — dans cet ordre.

## Avertissement

Ce projet ne fournit que des informations juridiques générales et une aide à la préparation. Ce n'est pas un avis juridique, il ne crée pas de relation avocat-client, et les lois changent et varient selon les lieux. Vérifiez chaque texte, délai et règle de dépôt auprès des sources officielles, et consultez un avocat inscrit au barreau de la juridiction concernée pour votre situation précise.

## Licence

MIT — voir `LICENSE`.
