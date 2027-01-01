[English](README.md) | [中文](README.zh-CN.md) | [日本語](README.ja.md) | **Français** | [Русский](README.ru.md) | [Español](README.es.md) | [العربية](README.ar.md)

# better-call-agent

![Better Call Agent](assets/banner.webp)

**Une compétence d'agent juridique, malin comme la rue et pensée pour la défense — édition mondiale. Conçu pour trouver des angles licites avec précision, sans promettre de résultat.**



## Ce qu'il fait

La plupart des IA juridiques répondent comme un manuel. Celui-ci travaille avec l'urgence d'un avocat de la défense, sans promettre de résultat — et lit les documents fournis comme un perceur de coffres écoute une serrure :

- **Plus affûté :** un audit des failles en neuf axes sur chaque affaire, dans la mesure du possible — prescription, compétence, qualité pour agir, procédure, chaînes de preuves, qualification juridique, quantum, exécution, levier de transaction. Les pièces de l'adversaire sont traitées comme l'aveu de leurs propres défauts.
- **Plus précis :** audit mot à mot des documents (dates, montants, signatures, tampons, annexes), reconstruction de la chronologie à la minute, preuves notées sur la légalité, la pertinence et la force probante, les chiffres recalculés depuis la source, les textes vérifiés dans leur version en vigueur lorsque les sources le permettent. Il est conçu pour repérer le chiffre transposé et la licence expirée que la lecture en diagonale manque.
- **Là où il aide le plus :** il est conçu pour ne pas fatiguer, ne pas survoler et ne pas tomber amoureux de la première théorie. Chaque angle est censé être livré avec sa note de solidité et son « coup fatal », pour que vous puissiez juger quelles portes semblent réelles et leur solidité.

1. **D'abord l'accueil du dossier** — les faits avant les conclusions. Qui, quoi, quand, quels documents existent, quel délai presse.
2. **Détection de la juridiction** — Chine, États-Unis, Royaume-Uni, UE, ou un autre système de common law / de droit civil / de droit islamique / de droit mixte, confirmé jusqu'à l'État/la province/la région. Le plan de jeu change avec le for.
3. **Déqualification de l'accusation / de la demande** — attaquez d'abord la qualification juridique : est-ce vraiment cette infraction, cette demande, ce montant ?
4. **L'audit des failles** — les neuf axes de recherche se trouvent dans `playbooks/loophole-audit.md` ; les six passes de précision dans `SKILL.md` (section « The precision engine »). Les deux s'exécutent à la profondeur du niveau d'examen, rendus sous forme de liste de failles classée.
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

La compétence commence par **vous laisser choisir votre pays**. Elle ne charge ensuite que le fichier de cette juridiction et ses sources officielles — aucun mélange de règles par-delà les frontières. Si vous ne choisissez pas, elle déduit des faits et énonce l'hypothèse à voix haute. **Il n'y a aucune juridiction par défaut** — ni les États-Unis, ni la Chine, ni le pays que suggère votre langue ; si le pays (et l'État/la province/la région, quand cela compte) n'est pas clair, la compétence demande au lieu de deviner, et étiquette le dossier (p. ex. `US-TX`, `GB-SCT`, `CA-QC`, `DE` + `EU`) pour qu'aucune règle du mauvais endroit ne s'y glisse.

**Fichiers dédiés — 10 pays plus le cadre UE/CEDH (les seules juridictions dotées de leur propre fichier) :**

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

**À titre de référence uniquement — squelettes de familles juridiques, pas une prise en charge dédiée.** Les quatre fichiers de famille (`jurisdictions/common-law.md`, `civil-law.md`, `islamic-law.md`, `mixed-law.md`) sont des modèles de départ pour les pays sans fichier dédié : ils servent uniquement à cadrer les questions et à trouver les sources officielles, jamais comme énoncé du droit de ce pays. Exemples qu'ils peuvent aider à situer :

- 🌍 Autres pays de common law (Nouvelle-Zélande, Singapour, Hong Kong, Irlande…)
- 🌍 Autres pays de droit civil (Espagne, Italie, Pays-Bas, Taïwan…)
- 🌍 Systèmes de droit islamique (Arabie saoudite, Iran, Pakistan, Malaisie, Émirats arabes unis, Égypte… — degré d'application variable ; confirmer le pays, la région et la juridiction)
- 🌍 Systèmes de droit mixte (Afrique du Sud, Israël, Philippines, Sri Lanka, Écosse, Louisiane, Québec…)

**Ajoutez votre pays :** copiez `jurisdictions/_template.md` en `jurisdictions/<code-pays>.md`, remplissez chaque section à partir de sources officielles (vérifiez ou étiquetez non vérifié), puis ajoutez le pays à la liste ci-dessus et au menu de sélection dans `SKILL.md`. Pull requests bienvenues — un pays par PR, sources officielles uniquement. Voir [CONTRIBUTING.md](CONTRIBUTING.md).

## Couverture

**10 fichiers pays dédiés plus le cadre UE/CEDH (11 fichiers de juridiction ; l'UE recoupe l'Allemagne/la France et n'est pas un 11e pays) et 26 playbooks (18 de matière + 2 permanents : audit des failles et porte de vérification + 6 moteurs : recherche juridique, stratégie offensive, charge de la preuve, conflit de lois, sécurité documentaire, moteur de délais)** — l'un des 26 est la porte de vérification des citations (`playbooks/citation-verification.md`), conçue pour contrôler les textes, décisions et délais cités par rapport aux sources officielles avant livraison lorsque ces sources sont disponibles, en isolant tout élément non vérifié — plus 10 cas de régression fictifs dans `evals/` pour détecter les régressions après modification.

| Fichier | Portée |
|---|---|
| `jurisdictions/cn.md` | Chine (continentale) |
| `jurisdictions/us.md` | États-Unis (fédéral + notes par État) |
| `jurisdictions/uk.md` | Royaume-Uni (accent Angleterre et pays de Galles) |
| `jurisdictions/eu.md` | Union européenne / cadre CEDH |
| `jurisdictions/jp.md` | Japon |
| `jurisdictions/de.md` | Allemagne |
| `jurisdictions/fr.md` | France |
| `jurisdictions/kr.md` | Corée du Sud |
| `jurisdictions/au.md` | Australie (fédéral + notes par État/territoire) |
| `jurisdictions/ca.md` | Canada (fédéral + notes par province ; droit civil québécois) |
| `jurisdictions/br.md` | Brésil |
| `jurisdictions/common-law.md` | Systèmes de common law en général (NZ, SG, HK, IE…) |
| `jurisdictions/civil-law.md` | Systèmes de droit civil en général (ES, IT, NL, TW…) |
| `jurisdictions/islamic-law.md` | Systèmes de droit islamique en général (SA, IR, PK, MY, AE, EG…) |
| `jurisdictions/mixed-law.md` | Systèmes de droit mixte en général (ZA, IL, PH, LK, Écosse, Louisiane, Québec…) |
| `playbooks/loophole-audit.md` | Manuel d’audit des failles — audit des failles : neuf axes, argumentation créative, analyse de l'adversaire, entraînement à la sensibilité |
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
| `playbooks/intellectual-property.md` | Propriété intellectuelle : marques, droit d'auteur, brevets, secrets d'affaires |
| `playbooks/tax.md` | Litiges fiscaux : contrôles, pénalités, recours, transfrontalier |
| `playbooks/immigration.md` | Immigration et visas : refus, éloignement, asile, travail et famille |
| `playbooks/bankruptcy.md` | Faillite et insolvabilité : décharge, exemptions, actions en annulation, recouvrement des créanciers |
| `playbooks/real-estate.md` | Immobilier : litiges d'achat, titre, défauts, défense contre la saisie |
| `playbooks/corporate-equity.md` | Sociétés et participations : litiges entre associés, devoirs des dirigeants, sorties |
| `playbooks/citation-verification.md` | Porte de vérification des citations : textes, décisions et délais contrôlés sur sources officielles lorsque disponibles ; le non-vérifié (unverified) est isolé et étiqueté |
| `playbooks/legal-research.md` | Moteur de recherche juridique : hiérarchie des sources, versions, autorité des précédents |
| `playbooks/offensive-strategy.md` | Stratégie offensive : demandes subsidiaires, reconvention, tiers, mesures provisoires/régulation |
| `playbooks/burden-of-proof.md` | Charge de la preuve et preuves : carte des éléments, standards, conservation |
| `playbooks/conflict-of-laws.md` | Conflit de lois : compétence, loi applicable, reconnaissance/exécution |
| `playbooks/document-security.md` | Sécurité documentaire : documents non fiables, défense anti-injection |
| `playbooks/deadline-engine.md` | Moteur de délais : enregistrements structurés et vérification des calculs |
| `examples/cn-traffic-appeal.md` | Exemple fictif : recours contre une contravention en Chine |
| `examples/us-dui-first-offense.md` | Exemple fictif : première conduite en état d'ivresse aux États-Unis |
| `examples/cn-loan-contract.md` | Exemple fictif : litige de prêt privé en Chine |
| `examples/us-debt-collection.md` | Exemple fictif : défense contre un recouvrement de dette aux États-Unis |
| `evals/` | 10 cas de régression fictifs avec grille de notation — à lancer après chaque modification |

## Installation

C'est une Agent Skill : un dossier de Markdown que lit votre agent. Pas de clé API, pas de serveur, aucune dépendance. Choisissez votre plateforme :

Le plus rapide : clonez, puis `python3 install.py --check-only` pour voir ce qui est détecté, et `python3 install.py` pour installer (bibliothèque standard uniquement, aucun réseau ; `--uninstall` pour retirer). Ou installez manuellement :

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
mkdir -p .cursor/rules
```

Créez `.cursor/rules/better-call-agent.mdc` :

```markdown
---
description: Better Call Agent — compétence d'avocat, choisir d'abord la juridiction
alwaysApply: false
---

Pour toute question juridique, lisez d'abord `.better-call-agent/SKILL.md` et suivez-le :
demandez le pays/la juridiction, puis ne chargez que le fichier correspondant de
`.better-call-agent/jurisdictions/` et le playbook pertinent de
`.better-call-agent/playbooks/`, et toujours
`.better-call-agent/playbooks/loophole-audit.md` +
`.better-call-agent/playbooks/citation-verification.md`.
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

Pour un usage ponctuel, dites simplement à Codex : « Lis `better-call-agent/SKILL.md` et suis-le comme compétence d'information et de préparation juridiques — pas comme avocat — pour cette affaire. »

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

## État et limites connues

Les limites honnêtes de la version actuelle — à lire avant de s'y fier :

- Seulement 10 fichiers pays dédiés plus le cadre UE/CEDH ; tout autre pays fonctionne sur un squelette de famille juridique (common law / droit civil / droit islamique / mixte) dont les règles doivent être vérifiées dans les sources officielles de ce pays avant usage.
- La couverture infranationale est inégale : les fichiers américain, australien, canadien et brésilien signalent les différences d'État/province sans être des panoramas complets, et le fichier britannique vise l'Angleterre et le pays de Galles — l'Écosse et l'Irlande du Nord doivent être vérifiées dans leurs propres sources.
- Les 10 fichiers pays dédiés plus l'UE ont vu leurs listes de sources officielles et leurs délais chiffrés vérifiés le 2027-01-01 (voir la ligne « Last verified » à portée limitée de chaque fichier) ; le reste de chaque fichier et les quatre squelettes de familles juridiques restent non vérifiés, et délais/montants sont souvent des concepts à vérifier. La porte de vérification étiquette **unverified** tout ce qui n'est pas contrôlé, mais elle ne peut pas contrôler les sources inaccessibles à l'agent.
- Aucune base de jurisprudence ou de lois en direct n'est fournie : la vérification dépend de la navigation/des outils de l'agent pour atteindre les sources officielles. Sinon, attendez-vous à des lacunes étiquetées, pas à des réponses silencieuses.
- Le texte central de la compétence est en anglais ; les sept README sont traduits, mais pas les fichiers de juridiction ni les playbooks. Les scripts de droits dans la rue sont une orientation générale, pas un substitut à un avis local en situation réelle.
- Les 10 cas d'eval sont des tests de régression fictifs du comportement (accueil, choix de juridiction, lignes rouges), pas un étalon d'exactitude juridique, et il n'y a ni dépôt/e-dépôt ni fonction d'orientation vers un avocat.

## Avertissement

Ce projet ne fournit que des informations juridiques générales et une aide à la préparation. Ce n'est pas un avis juridique, il ne crée pas de relation avocat-client, et les lois changent et varient selon les lieux. Vérifiez chaque texte, délai et règle de dépôt auprès des sources officielles, et consultez un avocat inscrit au barreau de la juridiction concernée pour votre situation précise.

## Licence

MIT — voir `LICENSE`.
