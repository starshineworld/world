---
id: prompts-tarh
title: Промты визряда — пилот «Первый набег» (стиль A, инструмент «а»)
type: prompts
work: series/gori-i-zhivi/books/book-1-pervyy-nabeg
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
6. **НЕ темнить** (правка владельца по тёмным кадрам): даже «тёмные/тихие» сцены держать **ярко и читаемо** — мрак заливать синим/угольным свечением, всё в кадре видно; никакого near-black/murky/underexposed. «Тёмная сцена» ≠ чёрный кадр.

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

### `ENEMY` — враг = ЛЮДИ (визуально человек!)
> На КАРТИНКЕ враг — **человек** (они воюют с людьми): обычные испуганные люди, мягкие/хрупкие рядом с каменным брутом. НЕ инопланетная тварь/гремлин/Голлум (рецидив генератора Ч.4). Остранение «мягкое без искры» — приём ПРОЗЫ, не повод рисовать не-человека.
`ordinary HUMAN people — clearly human, soft, pale, fragile beside the stone brutes; frightened civilians, normal human faces and bodies; never heroic or menacing, just soft and afraid; NOT aliens, NOT creatures`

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

## ОБЛОЖКА — УТВЕРЖДЕНА (v7, 2026-06-24) ✅ ФИНАЛ С ТЕКСТОМ
> Облик/композиция/тон/НАДПИСИ владельцем приняты на v7 (кайдзю-стек якорей). Текст на картинке вышел чисто — оставляем как есть, наложение в пост НЕ нужно. Промт ниже = v7.

## ОБЛОЖКА (v7)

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

## Ч.3 — ОРБИТА из тесного стручка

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
LIGHT: the interior is DIM BUT CLEARLY READABLE — NOT black, NOT murky — strongly filled by blue glow spilling from the porthole and by ember light on the faces and on the brutes' glowing cracks; everything in the pod is visible; bright bold comic lighting, not a dark muddy frame.
COMPOSITION: the cramped interior fills ~55% of the frame, the bright porthole a larger glowing disc (~35%) right-of-center; the squashed face in the near foreground at left; a dangling clawed paw entering from top; keep the whole image legible and punchy.
SCENE: the claustrophobic dark warm interior of a cramped grown BONE drop-pod PACKED FULL of stone-hided brutes crammed shoulder to shoulder like sardines in a barrel, bodies and bony crests jammed in; another brute's big clawed paw dangles from above into frame.
SUBJECT (near foreground): a young heavy humanoid brute — hide of cracked dark BASALT-STONE plates with faint dim glowing blue cracks, a bony CREST instead of horns, jutting TUSKS, one wide ember-orange eye — presses his SNOUT and cheek FLAT against a small round cloudy MEMBRANE-PORTHOLE, face squished and distorted against the glassy bone.
THROUGH THE PORTHOLE (bright, distant, the brightest part): a BATTLE OVER A PLANET — far below a curved WORLD-BOWL with a city under a soapy translucent bubble-DOME; a colossal coal-black LIVING beast-ship of organic bone (not metal) hangs above hurling mountain-sized BLUE ether bolts down onto the dome (flashing, cracking); thin cold WHITE fire-streaks rise from below; more plain bone pods rain down like a swarm.
PALETTE: charcoal-black interior, ember-orange highlights, cold blue-white battle in the window.
STYLE: heroic graphic-novel ink-and-color, bold outlines, cel-shaded, moody dim interior but READABLE and punchy (not dark/murky), bright bold NOT grimdark.
--no near-black murky underexposed image, no skulls, skull faces on pods, skull emblems, warhammer khorne, no text, no lettering, no latin letters, no english words, no clutter, no fur, hair, scales, feathers, horns, antlers, human hands/fingers/palms, green orc skin, riveted metal hull/spaceship, grimdark gloom, slime, photorealism
```

---

## Ч.1 — СТАН КИШИТ ✅ принят (establishing, эталон густоты)

- **Задача:** живой стан внутри туши-корабля — кишение жизни, синие костры, ярусы без дна; показать мир-вещество (тут густота — самоцель).
- **Референсы:** teeming-life composition — Pieter Bruegel the Elder (множество мелких живых сценок в одном кадре); линия/чёрные массы — Mike Mignola; фигуры/тон — Frank Frazetta. Crisp comic, не painterly.
- **Камера:** широкий establishing, взгляд через каверну многоярусного нутра вниз без дна.
- **Свет:** десятки синих костров из костяных чаш — главный свет; тёплое свечение живых жилистых стен; вглубь — россыпь синих «углей».

```text
Comic-book pulp illustration, vertical, wide establishing shot, teeming with life.
TASK: the bustling interior warren of a living beast-ship — show a whole world swarming with life, dense and vivid but coherent.
REFERENCES: teeming many-vignette composition of Pieter Bruegel the Elder; bold inked shapes and blacks of Mike Mignola; heroic figures of Frank Frazetta. Crisp cel-shaded comic, not painterly.
SCENE: the vast cavernous nested interior of a LIVING beast-ship — tiers, nooks and ledges plunging down into a bottomless chasm, swaying bone walkways over the drop, warm living veined walls; dozens of blue ETHER-FIRE bowls glowing everywhere down to the dark depths (distant sparks like embers far below); no smoke.
SWARMING WITH LIFE (many small vignettes): heavy stone-hided brutes (cracked dark basalt-stone plates with glowing blue cracks, bony CREST not horns, tusks, ember eyes) lounging and brawling around fires; females; CHILDREN swarming and scrapping underfoot; throngs of small skinny servant-creatures (waist-high, NO crest, NO glow, strung with bone tally-beads) counting, hauling, scurrying; tusked BOARS (bristly hide, bony snout, NO crest/no glow) shoving and licking the blue fire at the bowls; a young brute bounding down the tiers.
PALETTE: charcoal-black, electric-blue glowing fire, ember-orange eyes, warm bone tones.
STYLE: heroic graphic-novel ink-and-color, bold outlines, cel-shaded, dense but readable, bright bold NOT grimdark.
--no skulls, warhammer khorne, no english text, no latin letters, no fur, hair, wool, scales, feathers, horns, antlers, human hands/fingers/palms, green orc skin, riveted metal hull/spaceship, sailing ship masts sails, grimdark gloom, slime, photorealism
```

---

## Ч.2 — ОБРЯД ВЕКШИ (тише, весомо)

- **Задача:** ночной обряд — молодые тянут синюю нить света к старому выгоревшему шаману; счёт-зёрна Долга; тихо, весомо, лёгкий холодок (не зловеще — усталый старик).
- **Референсы:** интимный тёплый свет в духе Georges de La Tour, но **ЯРЧЕ и читаемо**; ясная графика — Mike Mignola; фигуры — Frazetta.
- **Камера:** средний, чуть сверху на круг сидящих молодых вокруг низкой синей чаши; нити света сходятся к согнутому старику.
- **Свет:** синий костёр + светящиеся нити/зёрна заливают сцену — **мрак подсвечен синим, все лица и фигуры читаются** (не near-black).

```text
Comic-book pulp illustration, vertical, quiet and weighty, warm glowing but clearly READABLE.
TASK: a hushed nighttime ritual — young warriors drawing threads of blue light to a spent old shaman; sacral, heavy, a faint chill (NOT sinister — a weary old man).
REFERENCES: intimate warm glow in the spirit of Georges de La Tour but BRIGHTER and clearly readable; bold inked clarity of Mike Mignola; figures of Frank Frazetta. Crisp cel comic, not painterly.
SCENE: a low blue ETHER-FIRE bowl in a nook, its glow lighting the whole scene so every figure reads clearly (dim and moody but NOT black); a ring of YOUNG stone-hided brutes (cracked basalt plates with glowing blue cracks, bony CREST not horns, tusks, ember eyes) sit knee to knee, drawing thin glowing BLUE LIGHT-THREADS up out of themselves; the threads converge above the circle into the cupped paws of a hunched OLD SHAMAN.
SUBJECT (old shaman): ancient, shrunken, burnt-out — his own cracks barely glow (a dying ember); over his palms float thin threads strung with small glowing SEED-BEADS (a tally of debt) which he tells with one claw; weary, sorrowful, not menacing.
DETAIL: one young brute in the circle has slumped, gone grey and spent, caught by a neighbor.
PALETTE: dim but READABLE — a strong warm pool of electric-blue glow lighting all the faces and the threads, ember eyes; moody, NOT black, NOT murky.
STYLE: heroic graphic-novel ink-and-color, bold outlines, cel-shaded, quiet moody glow but clearly readable (not dark/murky), bright bold NOT grimdark.
--no near-black murky underexposed image, no pitch-black background, no skulls, warhammer khorne, no english text, no latin letters, no fur, hair, scales, feathers, horns, antlers, human hands/fingers/palms, green orc skin, riveted metal hull/spaceship, grimdark gloom, slime, photorealism
```

---

## Ч.4 — ЛИЦО (разворот сочувствия)

- **Задача:** Тарх лоб-в-лоб с **перепуганным ЧЕЛОВЕКОМ** в закуте; обломок занесён, но лапа не идёт; никто не бьёт. Враг = ЧЕЛОВЕК (они воюют с людьми!) — мягкий, хрупкий рядом с каменным брутом; разворот сочувствия. **НЕ инопланетная тварь/гремлин/Голлум.** (Остранение — в прозе, не в облике врага.) Без крови.
- **Референсы:** ведёт жёсткий комикс — Mike Mignola (плоская графика, ink, как на обложке); драматичная постановка standoff'а в духе Caravaggio (ТОЛЬКО постановка/свет, держать крупный комикс, НЕ живопись); фигура-громада — Frazetta. **Не уходить в полу-реализм/рендер — стиль как у обложки.**
- **Камера:** тесный глухой закут, чуть из-за плеча/сбоку Тарха — его громада нависает, мелкое существо вжато в угол.
- **Свет:** хаотичный жёлтый чужой свет из прохода + слабый синий от трещин Тарха; тенебризм.

```text
Comic-book pulp illustration, vertical, tense tenebrist two-figure standoff.
TASK: a young stone brute face to face with a small soft creature cornered in a dead-end nook — his crude blade raised but his paw frozen, neither striking; two monsters each terrifying to the other. No gore.
REFERENCES: lead with BOLD CRISP COMIC look matching the cover — Mike Mignola flat graphic shapes and ink; dramatic standoff staging in the spirit of Caravaggio (STAGING/LIGHT ONLY, keep it crisp comic, NOT painterly, NOT a realistic render); figure of Frank Frazetta.
SCENE: a cramped dead-end nook of a dead settlement, lit by warm-yellow light from the passage behind; moody but everything readable.
SUBJECT A (looming): a huge YOUNG stone-hided brute — cracked dark basalt plates with faint blue cracks, bony CREST not horns, jutting TUSKS, ember eyes, war-paint stripes — half-turned, a crude jagged BONE SHARD raised but HELD, paw frozen, hesitating, unsettled.
SUBJECT B (cornered): an ordinary HUMAN PERSON — clearly and unmistakably HUMAN, NOT an alien, NOT a creature, NOT a goblin/gremlin/gollum — a frightened civilian (a slight young human), soft, pale and fragile beside the towering stone brute; plain human skin, a normal human face with wide terrified human eyes welling with tears, trembling, pressed into the corner; he grips a LONG, STRAIGHT, MACHINED cold-steel BLADE (a clean man-made long blade / bayonet-spear, neatly forged — contrasting the brute's crude chipped bone shard), thrusting it up at the brute with shaking hands but too terrified to strike; small and pitiful, evoking pity. Keep him partly in shadow for a touch of mystery, but unmistakably a human being.
MOOD: a held breath, dread and pity, neither strikes; the human holds a long blade but cannot bring himself to use it.
PALETTE: moody but READABLE — warm-yellow light filling the nook, faint blue from the brute's cracks; tense shadows but everything visible, NOT black, NOT murky.
STYLE: crisp BOLD CEL-SHADED COMIC with flat graphic inks like a comic-book cover (match the cover's style), strong outlines, moody readable lighting; NOT painterly, NOT semi-realistic, NOT a rendered illustration, bright bold NOT grimdark.
--the cornered figure must be a HUMAN holding a long straight machined cold-steel blade (NOT a firearm, NOT a gun, NOT a short stick): no alien, no gremlin, no goblin, no gollum, no grey alien, no bald monster, no non-human creature, no big black alien eyes; no painterly rendering, no semi-realism, no realistic render (keep bold flat comic); no near-black murky underexposed image, no gore, no blood spray, no skulls, warhammer khorne, no english text, no latin letters, no fur, hair, scales, feathers, horns, antlers on the brute, no green orc skin, no human hands/fingers on the brute, riveted metal hull/spaceship, slime, photorealism
```

---

## Ч.5 — БИВАК / ТРАВЁЖКА У КОСТРА (комизм-быт, окопная-озорная)

- **Задача:** ночной бивак на взятом; синий костёр, травёжка; мелкий хитрец-сказитель кует герою миф, орда гогочет; тепло братства с лёгкой горчинкой (раненый в стороне).
- **Референсы:** тёплая костровая повествовательная сцена — Howard Pyle / N.C. Wyeth (классическая нарративная иллюстрация у огня); линия — Mignola; фигуры — Frazetta.
- **Камера:** средний, кольцо у костра среди мёртвых развалин.
- **Свет:** большой синий костёр снизу — тёплый-бликующий по мордам; вокруг ночь и руины.

```text
Comic-book pulp illustration, horizontal 3:2, warm firelit camp scene.
TASK: a night bivouac on captured ground — a campfire, tall tales, a sly little teller spinning a hero's legend while the warband roars; warm soldierly camaraderie with a touch of bitterness.
REFERENCES: warm firelit narrative illustration of Howard Pyle and N.C. Wyeth; bold inked blacks of Mike Mignola; figures of Frank Frazetta. Crisp cel comic, not painterly.
SCENE: a big blue ETHER-FIRE bonfire among dead grey alien ruins; a ring of stone-hided brutes (cracked basalt plates with blue cracks, bony CREST not horns, tusks, ember eyes) lounging, drinking from horns, gnawing roast boar on spits.
FOCUS: a SMALL skinny servant-creature (waist-high, NO crest, NO glow, bone tally-beads) standing up on a crate, gesturing big, telling a tall tale; the brutes roar with laughter and point at a YOUNG hero brute who hunches and looks away, sheepish.
DETAIL (quiet, to the side): a maimed brute lying among wounded in the shadow, a missing arm, dim — a bitter note, not centered.
PALETTE: black night, electric-blue firelight, ember eyes, warm bone, sparse burnt-orange war-paint.
STYLE: heroic graphic-novel ink-and-color, bold outlines, cel-shaded, warm and rowdy, NOT grimdark.
--no skulls, warhammer khorne, no english text, no latin letters, no fur, hair, scales, feathers, horns, antlers, human hands/fingers/palms, green orc skin, riveted metal hull/spaceship, grimdark gloom, slime, photorealism
```

---

## Ч.6 — ДРАХ ВБИРАЕТ ОРДУ (реверс-кульминация, эпик-горечь)

- **Задача:** живая туша-корабль села НИЗКО к самой земле, разверзлась низом — жерло у грунта; орда **ЗАБЕГАЕТ внутрь НА НОГАХ** (не залетает!), жилы только **волокут упавших ПО ЗЕМЛЕ**; стяги кроют отход; масштаб + горечь (ушли битыми).
- **Референсы:** масштаб/атмосфера — John Harris; живой левиафан/жилы — Wayne Barlowe; линия — Mignola.
- **Камера:** широкий нижний, громадная угольная туша **низко над землёй**, раскрытое жерло **спускается к самому грунту** (как пасть выброшенного на берег левиафана); орда бежит в него по земле.
- **Свет:** холодные серые сумерки пустоши + тёплое рыже-синее жерло у земли + синие стяги; вдали — тонкий холодный белый огонь врага.
- **КЛЮЧ-правка:** брутья **на ногах, бегут по грунту** в пасть — НЕ парят, НЕ вздёрнуты жилами в воздух (рецидив: «залетали»). Жилы низкие, по земле, тащат лежачих.

```text
Comic-book pulp illustration, horizontal, epic wide low shot, vast scale, bitter.
TASK: a colossal LIVING beast lands LOW over a grey waste and opens its underside into a glowing maw down at GROUND LEVEL; a battered horde RUNS INTO the maw ON FOOT under fire; huge scale, grim-but-not-hopeless (they escape battered).
REFERENCES: vast atmospheric sci-fi scale of John Harris; living biomechanical leviathan and tendrils of Wayne Barlowe; bold inked blacks of Mike Mignola. Crisp comic, not muddy.
SUBJECT (dominant): a COLOSSAL coal-black LIVING beast-leviathan — an organic ribbed BONE hull like a vast whale-beast, NOT a metal ship, NOT a sailing ship with masts, blue ether-fire glowing in its cracks; it has settled LOW, almost touching the ground, and its underside SPLITS OPEN into a warm rust-and-blue glowing inner MAW that reaches DOWN TO THE GROUND like a beached whale's mouth — a low opening the horde can run straight into.
THE HORDE (key): a battered, dimmed war-horde of stone brutes RUNNING ON FOOT across the grey ground, scrambling up into the low ground-level maw, feet on the earth — NOT flying, NOT floating, NOT lifted into the air; low living TENDRILS snake along the GROUND and drag FALLEN/wounded brutes in across the dirt (they do not hoist crowds up through the air).
AROUND: blue ether-bolts firing from the beast to cover the retreat; thin cold WHITE enemy fire-streaks from far off; one flank of the living hull scorched black where white fire struck (bleeding dim blue); dragged wounded.
LIGHT/PALETTE: cold grey twilight waste, warm rust-blue glow from the low maw, electric-blue bolts, cold white distant enemy fire.
STYLE: heroic graphic-novel ink-and-color, bold outlines, cel-shaded, vast and bitter, NOT grimdark gore.
--no brutes flying, no floating figures, no figures lifted high into the air, no airborne horde, no levitation; no skulls, warhammer khorne, no sailing ship masts sails rigging, no metal spaceship hull, no english text, no latin letters, no fur, hair, scales, feathers, horns, antlers, human hands/fingers/palms, green orc skin, slime, photorealism
```

---

## Ч.7 — ПИР В НУТРЕ ДРАХА (финал, удаль-тепло)

- **Задача:** победный пир в тёплом рыжем нутре живой туши; дележ добычи, снежный ком славы, кишение, мелкота на герое; удаль/веселье/тепло с лёгкой горчинкой (раненый в глуби).
- **Референсы:** teeming-feast composition — Pieter Bruegel the Elder (крестьянский пир, кишение); тёплая нарративность — Howard Pyle; линия — Mignola.
- **Камера:** широкий, тёплое каверное нутро, костровой пир.
- **Свет:** рыже-тёплое свечение живых стен + синие костры; густо, тепло.

```text
Comic-book pulp illustration, vertical, wide warm teeming feast.
TASK: a victory feast in the warm glowing interior of a living beast-ship — loot shared out, a young hero swarmed and cheered, dense rowdy joy with a faint bitter note.
REFERENCES: teeming peasant-feast composition of Pieter Bruegel the Elder; warm firelit narrative of Howard Pyle; bold inked blacks of Mike Mignola. Crisp cel comic, not painterly.
SCENE: the warm rust-and-blue glowing living interior (veined walls) of a beast-ship; tall blue ETHER-FIRE bonfires; stone-hided brutes (cracked basalt plates with blue cracks, bony CREST not horns, tusks, ember eyes) feasting — roaring, drinking from horns, arm-wrestling, tearing roast boar.
LIFE: throngs of small skinny servant-creatures (NO crest, NO glow, bone tally-beads) counting heaps of loot; CHILDREN swarming and climbing on a big YOUNG hero brute at the center who grins, sheepish-proud, hoisted as the center of attention; a chief dividing the loot piles; tusked boars at a feed-trough.
DETAIL (quiet, in the dim depths): a maimed brute among the wounded — a faint bitter note, not centered.
PALETTE: warm rust glow, electric-blue fire, ember eyes, bone, sparse burnt-orange.
STYLE: heroic graphic-novel ink-and-color, bold outlines, cel-shaded, warm dense rowdy, bright bold NOT grimdark.
--no skulls, warhammer khorne, no english text, no latin letters, no fur, hair, scales, feathers, horns, antlers, human hands/fingers/palms, green orc skin, riveted metal hull/spaceship, sailing ship masts sails, grimdark gloom, slime, photorealism
```

## Лог
- 2026-06-24 — стиль A + инструмент «а» утв.; пробные промты (обложка + орбита Ч.3).
- 2026-06-24 — правки по 1-м генерациям: EN-only промты; надписи RU явно; не пестрить; долой черепа/гримдарк; шкура — базальтовые плиты; орбита перекадрована (сельди в бочке/морда в окно/бой над планетой).
- 2026-06-24 — правки по обложке-v2: вернуть КЛЫКИ; морда дерзкая, НЕ «добрая»; не писать «kharg» → полное описание расы; структурировать промт блоками.
- 2026-06-24 — **усиление формата:** markdown-структура (подблоки задача/камера/свет/композиция/субъект/фон/палитра/надписи + готовый промт в код-блоке) + **конкретика** (ракурс, свет-направление, поза, выражение, точные цвета/hex, кадр/формат-AR, пропорции). Обложка→v3, орбита→v2 в новом формате. [issue #109]
