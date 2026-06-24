---
id: prompts-tarh
title: Промты визряда — пилот «Первый набег» (стиль A, инструмент «а»)
type: prompts
work: stories/tarh
status: WORK (пробные кадры — на сверку владельцу)
updated: 2026-06-24
---

# Промты визряда «Первый набег»

Стиль **A (heroic graphic-novel / пульп-обложка)**, инструмент **«а»** (промты от меня → генерит владелец). Облик железно — `_oblik-ref.md` §0.

## Правила промта (директивы владельца 2026-06-24)

1. Промт — **только английский**. По-русски — только надписи на картинке (если есть).
2. **Слово «kharg/кхарг» НЕ писать** — сеть не знает; давать **полное описание расы** (блок `RACE`).
3. Промт **структурировать блоками** (см. шаблон ниже) + давать **конкретику** (ракурс, свет, поза, выражение, точные цвета, кадрирование), не общие слова.
4. Надписи — **RU only, явно**: что есть и чего нет. Кириллицу генераторы корёжят → для финала лучше БЕЗ текста, титул наложу в пост.
5. **Не пестрить** (чисто, ограниченная палитра, один фокус). **Долой черепа/гримдарк** — морды/раскраска, не черепа.

## Шаблон кадра

> **Задача** (1 строка) · **Камера/ракурс** · **Свет** · **Композиция/кадр** · **Субъект(ы)** (буллеты конкретики) · **Фон** · **Палитра** · **Надписи** · готовый **PROMPT (EN)** в код-блоке · **Negative**.

---

## БИБЛИОТЕКА ОПИСАНИЙ (блоки-кубики, НЕ называть расу по имени)

### `RACE` — раса (базовый блок)
`a towering, heavy, broad-shouldered humanoid brute (roughly 2.5 m, thick-limbed); hide of cracked dark BASALT-STONE plates (matte, like cooled lava) with thin glowing electric-blue cracks running between the plates — NOT fur, NOT scales, NOT smooth skin; a low ridge of bony CREST plates running over the skull and down the spine INSTEAD OF horns; a heavy blunt snout with prominent jutting lower TUSKS; deep-set glowing ember-orange eyes; thick CLAWED paws (three-four heavy claws, not human fingers)`

### `TARH` — герой
`clearly a YOUNG TEENAGER of the race — already huge and broad, but boyish: smooth youthful face-plates with few cracks and no wrinkles, a softer rounder jaw, eager boyish cockiness (NOT a hardened middle-aged veteran, NOT scarred, not 40 years old); his blue cracks glow only FAINTLY and DIMLY — noticeably WEAKER than the surrounding horde, who glow brighter blue than he does (he is the weak ember, the underdog); a crooked predatory fanged half-GRIN with jagged teeth and jutting tusks (a beast maw, NOT even human teeth, not a human smile), a sharp narrowed predatory squint, swagger and bravado; burnt-orange tribal WAR-PAINT stripes on cheek and shoulder; a worn leather HARNESS-strap across the bare chest and a short, stubby, blunt, chipped crude BONE OFFCUT slung on his back (a poor crude tool, not a real blade, small)`

### `DRAKH` — туша-корабль
`a colossal coal-black LIVING beast-ship — an organic BONE hull, ribbed and grown, NOT a metal spaceship, daubed with a few crude PAINTED FACES and burnt-orange war-paint, faint blue ether-fire glowing along its hull cracks`

### `HORDE` — орда фоном
`out-of-focus silhouettes of a war-horde of the same stone brutes, rows of glowing ember-orange eyes in the gloom`

### `BONFIRES` — костры
`two or three tall columns of living blue ether-fire rising from bone braziers, no smoke`

### `POD` — капсула
`a grown BONE drop-pod, egg-shaped, plain ribbed bone in dark resin streaks, one small round cloudy membrane porthole (no faces, no decoration on it)`

### `ENEMY` — враг-«мягкие» (до reveal, остранение)
`small soft pale hairless creatures, NO stone hide, NO crest, NO inner glow — unlit and dark inside; plump round wet frightened eyes, RED blood; never heroic or menacing, just soft and afraid`

### `STYLE` — стиль (общий)
`heroic graphic-novel ink-and-color, bold confident inked outlines, cel-shaded volumes, LIMITED palette, strong cinematic rim-light, clean uncluttered composition with one clear focal point, bright bold heroic mood, NOT grimdark, NOT muddy`

### `NEG` — негатив (общий)
`--no skulls, skull motifs, skull faces on pods/ships, skeleton trophies, warhammer khorne edginess, no clutter, no busy detail spam, no extra banners, no english text, no latin letters, no garbled text, no fur, hair, wool, scales, feathers, horns, antlers, human hands, human fingers/palms, green orc skin, riveted metal hull/spaceship, grimdark gloom, slime, photorealism`

---

## ПРОБА 1 — ОБЛОЖКА (v3)

- **Задача:** геройская обложка — крутой, дерзкий, обаятельный молодой воин; продать тон «удалые, не противные». Клыки видны, оскал нагловатый (НЕ «добрый»).
- **Формат/кадр:** вертикаль 2:3 (книжная обложка). Поясной портрет; голова в верхней трети (под заголовком), грудь/плечи заполняют низ; **сверху воздух под титул**.
- **Камера:** лёгкий нижний ракурс, три четверти; **герой ПОМЕНЬШЕ в кадре** (средний план, не во весь рост) — чтобы за ним читалась разожжённая орда.
- **Свет (КЛЮЧ v5):** главный свет — **ярко разожжённая орда СЗАДИ** (синее полыхает за ним); герой **тёмной тенью/полусилуэтом** на этом ярком фоне, обведён синим контровым; его собственные швы тлеют ЕЛЕ. Underdog подаём НЕ тем, что он подсвечен-тусклый, а тем, что **фон горит, а он — тёмный**.
- **Поза:** коготь-лапа держит **заострённый щербатый костяной обломок** у плеча; разворот в три четверти, дерзкая расслабленная сила.
- **Выражение/возраст:** **МОЛОДОЙ пацан** (гладкие плиты, мягче челюсть, задор юнца — НЕ ветеран 40+), кривозубо-клыкастый хищный полуоскал (НЕ человечьи зубы), хищный прищур, кураж.
- **Свечение (важно):** **орда сзади ЯРКО горит** синим (много горящих, яркие швы/угли-глаза, костры в рост); **Тарх — тёмный** на их фоне, швы еле тлеют. Он underdog = тёмная тень против зарева.
- **Палитра:** угольно-чёрный (#1a1c1f) шкура + электрик-синие швы (#2db4ff) + оранжевые угли-глаза/раскраска (#ff7a1a) + бледная кость (#cfc7b3). 4 цвета, не больше.
- **Надписи (RU only):** заголовок `ПЕРВЫЙ НАБЕГ` (крупно, сверху); подзаголовок `Гори вполнакала` (мелко, под ним). Больше ничего. *(Чище — без текста: убрать строку TEXT, добавить в негатив `no text, no lettering`; наложу титул в пост.)*

```text
Comic-book pulp cover illustration, vertical 2:3 book cover.
TASK: a bold, cocky, charismatic heroic character cover — cool and swaggering, bright and heroic, not grim.
CAMERA: slight low angle, three-quarter; the hero is SMALLER in frame (medium shot, not filling it) so the blazing horde reads behind him.
LIGHT: the MAIN light comes from a brightly BLAZING horde BEHIND him (blue fire glowing strong behind); the hero stands as a DARK near-silhouette / shadow against that bright glow, edged by a thin blue rim-light; his own cracks glow only very faintly. Underdog by contrast — bright background, dark hero.
COMPOSITION: medium shot, the hero a dark shape in the foreground at center, plenty of bright burning horde and fires visible behind and around him; empty space at the very top for a title.
SUBJECT (foreground, a DARK shape): a heavy broad-shouldered humanoid brute, hide of cracked dark BASALT-STONE plates (matte, like cooled lava) with only FAINT dim electric-blue cracks (not fur, not scales), a low ridge of bony CREST over skull and spine instead of horns, a heavy blunt snout with prominent jutting lower TUSKS, deep-set glowing ember-orange eyes, thick clawed paws; clearly a YOUNG TEENAGER — boyish: smooth youthful face-plates, softer rounder jaw, eager boyish cockiness, NOT a middle-aged veteran, not scarred; a crooked predatory fanged half-GRIN with jagged teeth and jutting tusks (a beast maw, NOT human teeth, not a human smile), a sharp narrowed squint, swagger; burnt-orange tribal war-paint stripes on cheek and shoulder; a worn leather HARNESS-strap across the bare chest, one clawed paw gripping a SHARPENED, jagged, chipped crude BONE SHARD with a pointed tip (a crude poor weapon, not a fine blade).
BACKGROUND (bright, the light source): a brightly BLAZING war-horde of the same stone brutes whose blue cracks glow STRONG and bright, many rows of glowing ember eyes; two or three tall columns of bright blue ether-fire from bone braziers; one colossal coal-black LIVING beast-ship of organic bone (not metal) daubed with a crude painted FACE. The horde burns bright; the hero is the dark figure in front.
PALETTE: charcoal-black hide, electric-blue glowing fire (bright behind, faint on hero), ember-orange eyes and war-paint, pale bone-white; four colors only.
STYLE: heroic graphic-novel ink-and-color, bold outlines, cel-shaded, strong blue rim-light, clean composition, bright bold NOT grimdark.
TEXT: Russian only — large title «ПЕРВЫЙ НАБЕГ» at top, small subtitle «Гори вполнакала»; no other text, no latin letters.
--no human teeth, even teeth row, human smile, middle-aged veteran face, heavy facial wrinkles, large clean blade, no skulls, skull motifs, skeleton trophies, warhammer khorne, no clutter, no busy detail spam, no extra banners, no english text, no latin letters, no garbled text, no fur, hair, wool, scales, feathers, horns, antlers, human hands/fingers/palms, green orc skin, riveted metal hull/spaceship, grimdark gloom, slime, photorealism
```

---

## ПРОБА 2 — Ч.3 ОРБИТА из тесного стручка (v2)

- **Задача:** масштаб-awe + остранение (космос показан, НЕ называется) через ТЕСНОТУ — «сельди в бочке». Контраст «тёмное тёплое нутро ↔ яркий холодный бой снаружи».
- **Формат/кадр:** горизонталь 3:2. Тёмное тесное нутро занимает ~70% кадра; **яркое окошко-мембрана — маленький светящийся диск** (~25%) справа/по центру.
- **Камера:** изнутри капсулы, чуть сбоку-сзади от прижатой морды; смотрим мимо неё на окошко.
- **Свет:** почти весь кадр тёмный (тёплые угли-блики на тесных телах); резкий холодный сине-белый свет бьёт из окошка, обводит морду и лапу контуром.
- **Композиция:** морда вплющена в окошко (передний план, слева); сверху в кадр свисает чужая лапа; тела/гребни набиты вокруг; в диске окошка — бой над планетой.
- **Палитра:** угольно-чёрное нутро + рыжие угли-блики + холодный сине-белый бой в окне.
- **Надписи:** нет.

```text
Comic-book pulp illustration, horizontal 3:2, dramatic.
TASK: claustrophobic awe shot — a packed troop pod, a face squashed flat to a tiny window, a vast battle seen outside; scale, vertigo, dread-and-awe.
CAMERA: from inside the pod, just behind and beside the pressed face, looking past it toward a small bright porthole.
LIGHT: most of the frame dark, warm ember highlights on cramped bodies; a hard cold blue-white light spills from the porthole, rim-lighting the snout and a dangling paw.
COMPOSITION: dark cramped interior fills ~70% of the frame; the glowing porthole is a small bright disc (~25%) right-of-center; the squashed face in the near foreground at left; a dangling clawed paw entering from top.
SCENE: the claustrophobic dark warm interior of a cramped grown BONE drop-pod PACKED FULL of stone-hided brutes crammed shoulder to shoulder like sardines in a barrel, bodies and bony crests jammed in; another brute's big clawed paw dangles from above into frame.
SUBJECT (near foreground): a young heavy humanoid brute — hide of cracked dark BASALT-STONE plates with faint dim glowing blue cracks, a bony CREST instead of horns, jutting TUSKS, one wide ember-orange eye — presses his SNOUT and cheek FLAT against a small round cloudy MEMBRANE-PORTHOLE, face squished and distorted against the glassy bone.
THROUGH THE PORTHOLE (bright, distant, the only bright spot): a BATTLE OVER A PLANET — far below a curved WORLD-BOWL with a city under a soapy translucent bubble-DOME; a colossal coal-black LIVING beast-ship of organic bone (not metal) hangs above hurling mountain-sized BLUE ether bolts down onto the dome (flashing, cracking); thin cold WHITE fire-streaks rise from below; more plain bone pods rain down like a swarm.
PALETTE: charcoal-black interior, ember-orange highlights, cold blue-white battle in the window.
STYLE: heroic graphic-novel ink-and-color, bold outlines, cel-shaded, dark cramped interior vs bright cold battle outside, NOT grimdark.
--no skulls, skull faces on pods, skull emblems, warhammer khorne, no text, no lettering, no latin letters, no english words, no clutter, no fur, hair, scales, feathers, horns, antlers, human hands/fingers/palms, green orc skin, riveted metal hull/spaceship, grimdark gloom, slime, photorealism
```

---

## Остальные 6 кадров — допишу после сверки пробы (тем же форматом)
Стан-кишит Ч.1 · обряд Векши Ч.2 · лицо Ч.4 · бивак-травёжка Ч.5 · Драх-вбирает Ч.6 · пир Ч.7 (каркасы — `_visryad-plan.md §3`).

## Лог
- 2026-06-24 — стиль A + инструмент «а» утв.; пробные промты (обложка + орбита Ч.3).
- 2026-06-24 — правки по 1-м генерациям: EN-only промты; надписи RU явно; не пестрить; долой черепа/гримдарк; шкура — базальтовые плиты; орбита перекадрована (сельди в бочке/морда в окно/бой над планетой).
- 2026-06-24 — правки по обложке-v2: вернуть КЛЫКИ; морда дерзкая, НЕ «добрая»; не писать «kharg» → полное описание расы; структурировать промт блоками.
- 2026-06-24 — **усиление формата:** markdown-структура (подблоки задача/камера/свет/композиция/субъект/фон/палитра/надписи + готовый промт в код-блоке) + **конкретика** (ракурс, свет-направление, поза, выражение, точные цвета/hex, кадр/формат-AR, пропорции). Обложка→v3, орбита→v2 в новом формате. [issue #109]
