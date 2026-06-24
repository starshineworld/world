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

> **Задача** (1 строка) · **Референсы** (1–3 якоря с ролями, блок `REFS`) · **Камера/ракурс** · **Свет** · **Композиция/кадр** · **Субъект(ы)** (буллеты конкретики) · **Фон** · **Палитра** · **Надписи** · готовый **PROMPT (EN)** в код-блоке (со строкой `REFERENCES:`) · **Negative**.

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

### `REFS` — референс-якоря (ПРАКТИКА; комбинировать по ролям)
> Называем реальных художников/работы и **размечаем роль** каждого (композиция / линия-техника / цвет-свет / существо-настроение). Генераторы понимают «in the style of …»; имена-якоря держат манеру воспроизводимой (как карточки стиля прозы). Дефолт-стек визряда (стиль A) — менять по кадру:
> - **COMPOSITION + heroic form:** Frank Frazetta (pulp heroic dynamism, powerful anatomy, dramatic low hero angle)
> - **LINE + graphic blacks + limited palette:** Mike Mignola / Hellboy (bold inked shapes, heavy black masses, spot glow, economy — kills clutter)
> - **CREATURE menace, appealing not gross:** Brom (heroic dark-fantasy creatures with charisma)
> - *(опц. эпик-кадры Драха/орбиты)* kaiju movie key art (Godzilla) для каменного титана; John Harris для sci-fi-масштаба
>
> Строка в промт: `REFERENCES: in the style of Frank Frazetta (heroic pulp composition and anatomy) and Mike Mignola / Hellboy (bold inked shapes, heavy blacks, limited palette, strong silhouette), creature menace in the spirit of Brom —`

### `NEG` — негатив (общий)
`--no skulls, skull motifs, skull faces on pods/ships, skeleton trophies, warhammer khorne edginess, no clutter, no busy detail spam, no extra banners, no english text, no latin letters, no garbled text, no fur, hair, wool, scales, feathers, horns, antlers, human hands, human fingers/palms, green orc skin, riveted metal hull/spaceship, grimdark gloom, slime, photorealism`

---

## ОБЛОЖКА — УТВЕРЖДЕНА (v7, 2026-06-24)
> Облик/композиция/тон владельцем приняты на v7 (кайдзю-стек якорей). **Финал:** прогнать тот же промт БЕЗ блока TEXT (+ негатив `no text, no lettering`) → чистую картинку, титул «ПЕРВЫЙ НАБЕГ / Гори вполнакала» наложить в пост (кириллица в генераторе плывёт: «ПЕРВЫЙ»→«ПЕРЫЙ»). Промт ниже = v7.

## ПРОБА 1 — ОБЛОЖКА (v7)

- **Задача:** геройская обложка — крутой, дерзкий, обаятельный молодой воин; продать тон «удалые, не противные». Клыки видны, оскал нагловатый (НЕ «добрый»).
- **Формат/кадр:** вертикаль 2:3 (книжная обложка). Поясной портрет; голова в верхней трети (под заголовком), грудь/плечи заполняют низ; **сверху воздух под титул**.
- **Камера:** нижний ракурс, три четверти; **герой КРУПНО, доминирует кадр** (грудь-голова), ясно читается как фокус.
- **Свет:** герой **освещён и чётко читается** (тёплый угли-подсвет морды + синий контур); фон — **РОВНОЕ синее зарево/марево**, без пёстрой толпы и кучи огней.
- **Поза:** коготь-лапа держит у плеча **заострённый щербатый костяной обломок** (острое жало, но кривой-плохонький); разворот в три четверти, дерзкая сила.
- **Выражение/возраст:** **молодой, но УЖЕ здоровый подросток-таран** (крупная челюсть, мощь; БЕЗ морщин/шрамов — но и НЕ ребёнок, НЕ ветеран 40+), кривозубо-клыкастый хищный полуоскал (НЕ человечьи зубы), хищный прищур, кураж.
- **Фон (КЛЮЧ v6 — однородный):** ровное синее свечение/дымка; орда — **смутная ТЁМНАЯ ОДНОРОДНАЯ масса** с редкими угольками-глазами, сильно размыта (не толпа отдельных морд); 1 костёр максимум; **БЕЗ корабля** (убрать — плодит «парусник» и пестроту). Тусклость-underdog тут НЕ форсим — отыграем во внутренних кадрах.
- **Палитра:** угольно-чёрный (#1a1c1f) шкура + электрик-синие швы (#2db4ff) + оранжевые угли-глаза/раскраска (#ff7a1a) + бледная кость (#cfc7b3). 4 цвета, не больше.
- **Надписи (RU only):** заголовок `ПЕРВЫЙ НАБЕГ` (крупно, сверху); подзаголовок `Гори вполнакала` (мелко, под ним). Больше ничего. *(Чище — без текста: убрать строку TEXT, добавить в негатив `no text, no lettering`; наложу титул в пост.)*

```text
Comic-book pulp cover illustration, vertical 2:3 book cover.
TASK: a bold, cocky, charismatic heroic character cover — cool and swaggering, bright and heroic, not grim.
REFERENCES: clean bold comic ink-and-color look — Frank Frazetta for heroic pulp composition and anatomy, Mike Mignola / Hellboy for bold inked shapes, heavy blacks and limited palette, modern Godzilla / kaiju key-art for the cracked-stone titan head, creature menace in the spirit of Brom; keep it crisp cel-shaded comic, not painterly.
CAMERA: slight low hero angle, three-quarter; the hero is LARGE and DOMINATES the frame (chest-up), clearly the focal point.
LIGHT: the hero is clearly LIT and readable — warm ember under-glow on the face plus a blue rim-light; the background is an EVEN soft blue glow, not a busy crowd.
COMPOSITION: chest-up portrait, head in the upper third, shoulders filling the lower frame, clear empty space at the very top for a title; single strong focal hero against a simple uniform background.
SUBJECT (foreground, large, dominant): a towering heavy broad-shouldered humanoid brute, hide of cracked dark BASALT-STONE plates (matte, like cooled lava) with glowing electric-blue cracks between the plates (not fur, not scales), a low ridge of bony CREST over skull and spine instead of horns, a heavy blunt snout with prominent jutting lower TUSKS, deep-set glowing ember-orange eyes, thick clawed paws; YOUNG but already a big hulking TEENAGE bruiser — strong heavy jaw and mass, smooth unscarred plates, eager cocky energy; NOT a small child, NOT a middle-aged scarred veteran; a crooked predatory fanged half-GRIN with jagged teeth and jutting tusks (a beast maw, NOT human teeth, not a human smile), a sharp narrowed squint, swagger; burnt-orange tribal war-paint stripes on cheek and shoulder; a worn leather HARNESS-strap across the bare chest, one clawed paw gripping a SHARPENED, jagged, chipped crude BONE SHARD with a pointed tip (a crude poor weapon, not a fine blade).
BACKGROUND (simple, UNIFORM, out of focus): an even soft field of blue ether glow and haze; a vague dark uniform mass of the horde with a few sparse glowing ember eyes, heavily blurred (NOT a crowd of distinct faces); at most one tall column of blue ether-fire. No ship.
PALETTE: charcoal-black hide, electric-blue glowing cracks, ember-orange eyes and war-paint, pale bone-white; four colors only.
STYLE: heroic graphic-novel ink-and-color, bold outlines, cel-shaded, strong blue rim-light, clean composition, bright bold NOT grimdark.
TEXT: Russian only — large title «ПЕРВЫЙ НАБЕГ» at top, small subtitle «Гори вполнакала»; no other text, no latin letters.
--no sailing ship, masts, sails, rigging, galleon, no busy crowd of distinct faces, no small child, no human teeth, even teeth row, human smile, middle-aged veteran face, heavy facial wrinkles, large clean blade, no skulls, skull motifs, skeleton trophies, warhammer khorne, no clutter, no busy detail spam, no extra banners, no english text, no latin letters, no garbled text, no fur, hair, wool, scales, feathers, horns, antlers, human hands/fingers/palms, green orc skin, riveted metal hull/spaceship, grimdark gloom, slime, photorealism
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
REFERENCES: inked graphic-novel look of Mike Mignola / Hellboy (heavy blacks, bold shapes, spot glow) for the dark cramped interior; sci-fi scale and atmosphere of John Harris for the battle seen through the window.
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
