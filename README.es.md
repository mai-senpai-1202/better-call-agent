[English](README.md) | [中文](README.zh-CN.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Русский](README.ru.md) | **Español** | [العربية](README.ar.md)

# better-call-agent

![Better Call Agent](assets/banner.webp)

**Una habilidad de agente jurídico con instinto callejero y mentalidad defensiva — edición global. Diseñado para encontrar ángulos lícitos con precisión, sin prometer un resultado.**



## Qué hace

La mayoría de las IA jurídicas responden como un libro de texto. Este trabaja con la urgencia de un abogado defensor, sin prometer un resultado, y lee los documentos aportados como un cerrajero escucha una cerradura:

- **Más afilado:** una auditoría de resquicios en nueve frentes en cada caso, cuando sea posible: prescripción, jurisdicción, legitimación, procedimiento, cadenas de prueba, calificación jurídica, cuantía, ejecución y palanca de negociación. La documentación de la otra parte se trata como una confesión de sus propios defectos.
- **Más preciso:** auditoría palabra por palabra de los documentos (fechas, cantidades, firmas, sellos, anexos), reconstrucción de la cronología al minuto, prueba puntuada por legalidad, pertinencia y peso, las cifras recalculadas desde la fuente, las normas verificadas en su versión vigente cuando las fuentes lo permiten. Está diseñado para detectar el dígito transpuesto y la licencia caducada que la lectura superficial pasa por alto.
- **Dónde más ayuda:** está diseñado para no cansarse, no leer por encima y no enamorarse de la primera teoría. Cada ángulo debe venir con su calificación de fuerza y su «golpe mortal», para que puedas juzgar qué puertas parecen reales y su solidez.

1. **Primero la admisión del caso**: hechos antes que conclusiones. Quién, qué, cuándo, qué documentos existen, qué plazo apremia.
2. **Detección de la jurisdicción**: China, EE. UU., Reino Unido, UE u otro sistema de common law / derecho civil / derecho islámico / derecho mixto, confirmado hasta el estado/provincia/región. El plan de juego cambia con el foro.
3. **Rebaja del cargo / la pretensión**: ataca primero la calificación jurídica: ¿es realmente ese delito, esa pretensión, esa cantidad?
4. **La auditoría de resquicios**: los nueve frentes de búsqueda están en `playbooks/loophole-audit.md`; las seis pasadas de precisión, en `SKILL.md` (sección «The precision engine»). Ambos se ejecutan con la profundidad que pida el nivel de revisión, con salida en forma de lista de resquicios ordenada.
5. **Agujeros de procedimiento y prueba**: ¿fue legal la detención? ¿La prueba se obtuvo, conservó y reveló correctamente? ¿Quién vio realmente qué?
6. **Guiones de negociación**: qué decir a la policía, a los fiscales, a las aseguradoras y a la otra parte, y qué no decir jamás.
7. **Riesgos y plazos**: cada respuesta termina con la exposición, los plazos y el siguiente paso concreto.
8. **Documentos**: esquemas para declaraciones, recursos, cartas de acuerdo y escritos de atenuación.

## Líneas rojas (innegociables)

- **Nada de fabricaciones.** Sin pruebas falsas, sin destruir pruebas, sin instruir a testigos para mentir, sin declaraciones falsas.
- **Sin suplantación.** Esto no es un abogado colegiado y nunca afirma serlo.
- **Sin planes de escape ilegales.** Encuentra espacio *dentro* de la ley —procedimiento, prueba, calificación, pena—, nunca fuera de ella.
- **Verifica la ley.** Las normas deben contrastarse con el texto oficial vigente. Todo lo no verificado se etiqueta como **no verificado**.
- **No es asesoramiento jurídico.** Para asuntos graves, contrata a un abogado colegiado local. Esta habilidad te ayuda a entender tu posición y a prepararte; no sustituye a un letrado.

## Elige tu país

La habilidad empieza dejándote **elegir tu país**. Después carga solo el archivo de esa jurisdicción y sus fuentes oficiales, sin mezclar reglas entre fronteras. Si no eliges, lo infiere de los hechos y enuncia la suposición en voz alta. **No hay jurisdicción por defecto** — ni Estados Unidos, ni China, ni el país que sugiera tu idioma; si el país (y el estado/provincia/región, cuando importa) no está claro, la habilidad pregunta en vez de adivinar, y etiqueta el asunto (p. ej. `US-TX`, `GB-SCT`, `CA-QC`, `DE` + `EU`) para que ninguna regla del lugar equivocado se cuele.

**Archivos dedicados: 10 países más el marco UE/CEDH (las únicas jurisdicciones con archivo propio):**

- 🇨🇳 China (continental)
- 🇺🇸 Estados Unidos (notas estado por estado; especifica siempre el estado)
- 🇬🇧 Reino Unido (enfoque en Inglaterra y Gales; Escocia / Irlanda del Norte señalados)
- 🇪🇺 Estados miembros de la UE (marco UE/CEDH + derecho del Estado miembro)
- 🇯🇵 Japón
- 🇩🇪 Alemania
- 🇫🇷 Francia
- 🇰🇷 Corea del Sur
- 🇦🇺 Australia (notas estado por estado; especifica siempre el estado/territorio)
- 🇨🇦 Canadá (notas por provincia; derecho civil de Quebec señalado)
- 🇧🇷 Brasil

**Solo como referencia: esqueletos de familias jurídicas, no compatibilidad dedicada.** Los cuatro archivos de familia (`jurisdictions/common-law.md`, `civil-law.md`, `islamic-law.md`, `mixed-law.md`) son plantillas de partida para países sin archivo dedicado: úsalos solo para plantear preguntas y encontrar fuentes oficiales, nunca como enunciado del derecho de ese país. Ejemplos que pueden ayudar a situar:

- 🌍 Otros países de common law (Nueva Zelanda, Singapur, Hong Kong, Irlanda…)
- 🌍 Otros países de derecho civil (España, Italia, Países Bajos, Taiwán…)
- 🌍 Sistemas de derecho islámico (Arabia Saudita, Irán, Pakistán, Malasia, Emiratos Árabes Unidos, Egipto… — el grado de aplicación varía; confirma país, región y tribunal)
- 🌍 Sistemas de derecho mixto (Sudáfrica, Israel, Filipinas, Sri Lanka, Escocia, Luisiana, Quebec…)

**Añade tu país:** copia `jurisdictions/_template.md` a `jurisdictions/<código-de-país>.md`, completa cada sección desde fuentes oficiales (verifica o etiqueta como no verificado) y luego añade el país a la lista anterior y al menú de selección de `SKILL.md`. Se aceptan pull requests: un país por PR, solo fuentes oficiales. Véase [CONTRIBUTING.md](CONTRIBUTING.md).

## Cobertura

**10 archivos de país dedicados más el marco UE/CEDH (11 archivos de jurisdicción; la UE se solapa con Alemania/Francia y no es un undécimo país) y 26 playbooks (18 de materia + 2 permanentes: auditoría de resquicios y puerta de citas + 6 motores: investigación jurídica, estrategia ofensiva, carga de la prueba, conflicto de leyes, seguridad documental, motor de plazos)** — uno de los 26 es la puerta de verificación de citas (`playbooks/citation-verification.md`), diseñada para contrastar las normas, precedentes y plazos citados con fuentes oficiales antes de entregar cuando esas fuentes están disponibles, aislando todo lo no verificado — más 10 casos ficticios de regresión en `evals/` para detectar roturas tras los cambios.

| Archivo | Alcance |
|---|---|
| `jurisdictions/cn.md` | China (continental) |
| `jurisdictions/us.md` | Estados Unidos (federal + notas estatales) |
| `jurisdictions/uk.md` | Reino Unido (enfoque en Inglaterra y Gales) |
| `jurisdictions/eu.md` | Unión Europea / marco del CEDH |
| `jurisdictions/jp.md` | Japón |
| `jurisdictions/de.md` | Alemania |
| `jurisdictions/fr.md` | Francia |
| `jurisdictions/kr.md` | Corea del Sur |
| `jurisdictions/au.md` | Australia (federal + notas por estado/territorio) |
| `jurisdictions/ca.md` | Canadá (federal + notas por provincia; derecho civil de Quebec) |
| `jurisdictions/br.md` | Brasil |
| `jurisdictions/common-law.md` | Sistemas de common law en general (NZ, SG, HK, IE…) |
| `jurisdictions/civil-law.md` | Sistemas de derecho civil en general (ES, IT, NL, TW…) |
| `jurisdictions/islamic-law.md` | Sistemas de derecho islámico en general (SA, IR, PK, MY, AE, EG…) |
| `jurisdictions/mixed-law.md` | Sistemas de derecho mixto en general (ZA, IL, PH, LK, Escocia, Luisiana, Quebec…) |
| `playbooks/loophole-audit.md` | Manual de auditoría de resquicios — auditoría de resquicios: nueve frentes, argumentación creativa, análisis del oponente, entrenamiento de sensibilidad |
| `playbooks/criminal-defense.md` | Flujo de defensa penal |
| `playbooks/traffic.md` | Controles de tráfico, multas, conducción ebria, accidentes |
| `playbooks/contract-dispute.md` | Disputas contractuales y de dinero |
| `playbooks/negotiation.md` | Guiones de negociación y acuerdo |
| `playbooks/labor.md` | Disputas laborales: salarios impagados, despido improcedente, accidente laboral, no competencia, horas extra |
| `playbooks/family.md` | Divorcio, reparto de bienes, custodia, órdenes de protección, acuerdos prenupciales |
| `playbooks/medical-dispute.md` | Disputas médicas por ambos lados: reclamaciones del paciente y defensa del proveedor |
| `playbooks/debt.md` | Cobro de deudas: defectos del pagaré, prescripción, medidas cautelares, ejecución |
| `playbooks/consumer.md` | Derechos del consumidor: múltiplos por fraude, reclamaciones a plataformas, quiebras de tarjetas prepago |
| `playbooks/administrative-penalty.md` | Sanciones administrativas: audiencia, reposición, litigio, ataques procedimentales |
| `playbooks/landlord-tenant.md` | Arrendador e inquilino: desahucio, fianza, alquileres atrasados, reparaciones |
| `playbooks/small-claims.md` | Reclamaciones de menor cuantía: presentación, prueba, sentencias en rebeldía, ejecución |
| `playbooks/intellectual-property.md` | Propiedad intelectual: marcas, derechos de autor, patentes, secretos comerciales |
| `playbooks/tax.md` | Litigios fiscales: inspecciones, sanciones, reconsideración, transfronterizo |
| `playbooks/immigration.md` | Inmigración y visados: denegaciones, expulsión, asilo, trabajo y familia |
| `playbooks/bankruptcy.md` | Quiebra e insolvencia: exoneración, exenciones, acciones de reintegración, recuperación de acreedores |
| `playbooks/real-estate.md` | Bienes raíces: litigios de compra, título, defectos, defensa ante ejecución hipotecaria |
| `playbooks/corporate-equity.md` | Sociedades y participaciones: litigios entre socios, deberes de administradores, salidas |
| `playbooks/citation-verification.md` | Puerta de verificación de citas: normas, precedentes y plazos contrastados con fuentes oficiales cuando estén disponibles; lo no verificado (unverified) se aísla y etiqueta |
| `playbooks/legal-research.md` | Motor de investigación jurídica: jerarquía de fuentes, versiones, peso del precedente |
| `playbooks/offensive-strategy.md` | Estrategia ofensiva: pretensiones subsidiarias, reconvención, terceros, medidas cautelares/regulación |
| `playbooks/burden-of-proof.md` | Carga de la prueba y evidencia: mapa de elementos, estándares, conservación |
| `playbooks/conflict-of-laws.md` | Conflicto de leyes: jurisdicción, ley aplicable, reconocimiento/ejecución |
| `playbooks/document-security.md` | Seguridad documental: documentos no confiables, defensa antiinyección |
| `playbooks/deadline-engine.md` | Motor de plazos: registros estructurados y verificación de cómputos |
| `examples/cn-traffic-appeal.md` | Ejemplo ficticio: recurso contra multa de tráfico en China |
| `examples/us-dui-first-offense.md` | Ejemplo ficticio: primera conducción ebria en EE. UU. |
| `examples/cn-loan-contract.md` | Ejemplo ficticio: disputa de contrato de préstamo privado en China |
| `examples/us-debt-collection.md` | Ejemplo ficticio: defensa ante cobro de deuda en EE. UU. |
| `evals/` | 10 casos ficticios de regresión con rúbrica de puntuación: ejecutar tras cada cambio |

## Instalación

Esto es una Agent Skill: una carpeta de Markdown que lee tu agente. Sin clave API, sin servidor, sin dependencias. Elige tu plataforma:

La vía más rápida: clona, luego `python3 install.py --check-only` para ver qué se detectó y `python3 install.py` para instalar (solo biblioteca estándar, sin red; `--uninstall` lo elimina). O instala manualmente:

### Claude Code

Clónala en tu directorio personal de habilidades y reinicia Claude Code (o abre una sesión nueva):

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git ~/.claude/skills/better-call-agent
```

Después haz tu pregunta legal: Claude carga la habilidad cuando el tema coincide. Actualización: `cd ~/.claude/skills/better-call-agent && git pull`.

### Cursor

Clona el repositorio en tu proyecto y añade una regla que apunte a la habilidad:

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git .better-call-agent
mkdir -p .cursor/rules
```

Crea `.cursor/rules/better-call-agent.mdc`:

```markdown
---
description: Better Call Agent — habilidad de abogado, elegir primero la jurisdicción
alwaysApply: false
---

Ante cualquier pregunta legal, lee primero `.better-call-agent/SKILL.md` y síguelo:
pregunta el país/la jurisdicción y carga solo el archivo correspondiente de
`.better-call-agent/jurisdictions/` y el playbook pertinente de
`.better-call-agent/playbooks/` y siempre
`.better-call-agent/playbooks/loophole-audit.md` +
`.better-call-agent/playbooks/citation-verification.md`.
```

### ChatGPT Codex

Clona el repositorio en tu proyecto y referencia la habilidad desde el `AGENTS.md` del proyecto:

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git better-call-agent
```

Añade esta línea al `AGENTS.md` en la raíz del proyecto:

```markdown
Para preguntas legales, lee primero `better-call-agent/SKILL.md` y síguelo: confirma el país/la jurisdicción y carga solo el archivo correspondiente de `better-call-agent/jurisdictions/` y el playbook pertinente de `better-call-agent/playbooks/`.
```

Para un uso puntual, dile a Codex: «Lee `better-call-agent/SKILL.md` y síguelo como habilidad de información y preparación jurídica — no como abogado colegiado — en este caso».

### Muse / cualquier otro agente

Sin instalación. Descarga o clona el repositorio, dale a tu agente `SKILL.md` más el archivo de jurisdicción y el playbook que necesites, y di: «Sigue esta habilidad. Mi país es ___. Mi caso: ___»

```bash
git clone https://github.com/mai-senpai-1202/better-call-agent.git
```

Sirve cualquier agente que lea Markdown (Muse, Codex, Cursor, OpenClaw o una ventana de chat normal con subida de archivos).

## Cómo usarla

Describe el problema como se lo contarías a un abogado en una oficina de centro comercial:

> "I got pulled over last night in Texas, blew 0.09, first offense. What do I do?"
>
> «我在北京开车被拍超速 30%，说要扣分罚款，怎么申诉？»

El agente debe: pedir los hechos que faltan, identificar la jurisdicción y después darte la calificación jurídica, los ángulos de procedimiento/prueba, un guion, los riesgos y los plazos, en ese orden.

## Estado y carencias conocidas

Límites honestos de la versión actual — léelos antes de confiar en ella:

- Solo 10 archivos de país dedicados más el marco UE/CEDH; cualquier otro país funciona con un esqueleto de familia jurídica (common law / derecho civil / derecho islámico / mixto) cuyas reglas deben verificarse en las fuentes oficiales de ese país antes de usarlas.
- La cobertura subnacional es desigual: los archivos de EE. UU., Australia, Canadá y Brasil señalan diferencias de estado/provincia sin ser panoramas completos, y el archivo británico se centra en Inglaterra y Gales — Escocia e Irlanda del Norte deben comprobarse en sus propias fuentes.
- Los 10 archivos de país dedicados más la UE tuvieron verificadas el 2027-01-01 sus listas de fuentes oficiales y los plazos cifrados (véase la línea «Last verified» de alcance limitado en cada archivo); el resto de cada archivo y los cuatro esqueletos de familias jurídicas siguen sin verificar, y plazos/importes suelen ser conceptos a verificar. La puerta de verificación etiqueta **unverified** lo no comprobado, pero no puede comprobar fuentes a las que el agente no llega.
- No se incluye ninguna base de jurisprudencia o leyes en vivo: la verificación depende de que la navegación/herramientas del agente alcancen las fuentes oficiales. Donde no lleguen, espera carencias etiquetadas, no respuestas silenciosas.
- El texto central de la habilidad está en inglés; los siete README están traducidos, pero los archivos de jurisdicción y los playbooks no. Los guiones de derechos en la calle son orientación general, no un sustituto del consejo local en un encuentro real.
- Los 10 casos de eval son pruebas de regresión ficticias de comportamiento (admisión, elección de jurisdicción, líneas rojas), no una referencia de exactitud jurídica, y no hay función de presentación/e-filing ni de derivación a abogados.

## Aviso legal

Este proyecto ofrece solo información jurídica general y ayuda de preparación. No es asesoramiento jurídico, no crea una relación abogado-cliente, y las leyes cambian y varían según el lugar. Verifica cada norma, plazo y regla de presentación en fuentes oficiales, y consulta a un abogado colegiado en la jurisdicción pertinente para tu situación concreta.

## Licencia

MIT: ver `LICENSE`.
