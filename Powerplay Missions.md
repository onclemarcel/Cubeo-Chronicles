# POWERPLAY MISSIONS — CMDR ONCLEMARCEL
## Aisling Duval playbook: weekly assignments, merit loops, mission type cards

> Technical document. No narrative here — the story lives in `Logbook.md`.
> Satellite of `In-Game Operations.md` §5 (Roadmap): the main line there holds phases and
> checkpoints; this file holds the Powerplay work. Created 25 September 2026 when §5 was split
> into satellite files (content moved, not rewritten).
> **How it grows:** cards are refined in place, never appended to as a log. A new lesson edits a
> checkbox or a pitfall line; a repeat run updates the card's **Stats** line. What *happened* in
> a session (raw material for the story) still goes to `In-Game Operations.md` §4.
> **References:** a bare `§N` points to `In-Game Operations.md`; "annex A1…B9" and ship names
> point to `Shipyard.md`; "Engineers" = `Engineers & Materials.md`.

---

## 0. STATUS

| | |
|---|---|
| Power | Aisling Duval — pledged |
| Rank | **67** (`PowerplayRank`, 7 Dec 2026 12:18 UTC) |
| Merits | **524,410** (`PowerplayMerits`, 7 Dec 2026 16:40 UTC) |
| Target | ✔ **Rank 34 reached 7 Nov 2026 11:37** (≈247,000 merits) — Prismatic Shields unlocked for Phase 4 (§5.4). No next rank target set yet |

---

## 1. THIS WEEK — tick of Thursday 3 December 2026

*Reset at every Thursday tick: delete last week's rows, after moving each result into its card's
Stats line (§4).* The 26 Nov week (**10 of 10**, Rank 63) is in the cards' Stats.

*Read 3 Dec 16:54 UTC from the Powerplay screen (10 screenshots, Medupe City), **6 d 14 h left**
(ends Thu 10 Dec ≈07:00 UTC). Ten assignments, **32,000 bonus merits** in all; two bounty
assignments (vouchers only need to be *earned*, not cashed). **8 of 10 done by 7 Dec 12:24**
(+36,446 merits since the tick, Rank 63 → 67); left: the two acquisition rows (1, 2). Plan the open ones:
`python tools/pp_week.py` (**Card** = kind of work, **System(s)** = a system or
`reinforcement` / `undermining` / `acquisition`, **Status** = `done / target`).*

| # | Assignment | Card | System(s) | Status | Merits |
|---|---|---|---|---|---|
| 1 | Earn bounties in **acquisition** systems (*Obtenez des primes dans des systèmes Acquisition*) — vouchers earned, cashing not needed | 4.5 | Shui Wei Sector VT-R b4-1 | 0 / 193,876 CR | 4,800 |
| 2 | Kill rival Power members in **acquisition** systems (*Tuer des membres d'une puissance rivale dans des systèmes en proie à une acquisition*) — a Lavigny-Duval Eagle at a Power emission signal, Col 285 Sector HR-S b18-4 (7 Dec 14:21), after twenty acquisition systems without a Power conflict zone; then **Kayimali**, found with `signals.py --find` (Aisling present, Winters 245 %, Lavigny-Duval 47 %, Grom 32 %): 8 Lawless Winters ships in a Power conflict zone, paid 7 Dec 16:40. Tricor before it had zones but no Aisling, and its kills counted for nothing (card 4.16) | 4.13 / 4.16 | Kayimali | ✔ 9 / 9 | 4,800 |
| 3 | Transport power goods to **reinforcement** systems — 12 *Contrats sous scellés d'Aisling*, collected in an Aisling Stronghold, delivered to a contact in a reinforcement system — 20 contracts collected at Medupe City, delivered at **West Market, Karsuki Ti** (Stronghold counts as reinforcement), paid 6 Dec 22:06 | 4.10 | Karsuki Ti | ✔ | 2,000 |
| 4 | Scan megaships in **reinforcement** systems — player megaships don't count — HIP 5623, Pira, Luphis (6 Dec), HIP 12766, CD-72 190, Rauraci, LTT 1289 ×3, Pangilagara, Mirolunts (7 Dec), paid 7 Dec 12:18 | 4.9 | reinforcement | ✔ 11 / 11 | 2,400 |
| 5 | Sell rare goods in **reinforcement** systems — bought and sold in different systems — 9 Locusts from West Market sold at **Veles Veil, Col 285 Sector XJ-O b20-4**, paid 6 Dec 22:11 | 4.1 | Col 285 Sector XJ-O b20-4 | ✔ | 2,000 |
| 6 | Earn bounties in **reinforcement** systems (*…systèmes Reinforcement*) — vouchers earned, cashing not needed — done at **LTT 1289** (Stronghold) instead: six wanted ships near B 7 and AB 1 a a (Kraits, Pythons, an Anaconda at 678,489 CR), paid on the 2nd kill, 7 Dec 12:03; 2.32M CR of vouchers in all | 4.5 | LTT 1289 | ✔ | 3,200 |
| 7 | Scan ships and wakes in **Col 285 Sector XJ-O b20-4** — 11 scans (ships, low- and high-energy wakes; an FSD wake scanner is needed for high-energy wakes), data handed in to any system friendly to Aisling — at the nav beacon, paid 6 Dec 22:42 | 4.2 | Col 285 Sector XJ-O b20-4 | ✔ | 2,000 |
| 8 | Hack holoscreens in the ports of **reinforcement** systems — 9, recon limpets — 10 hacks at Moosey's Rest, a relog after each, paid on the 9th (7 Dec 07:46). Peaceful Box Retreat (Coriolis) visited first | 4.7 | Shui Wei Sector TY-R b4-6 | ✔ | 2,400 |
| 9 | Kill rival Power members in **Shui Wei Sector VT-R b4-5** — ships or people — Power emission and convoy distress signals, 10 Lavigny-Duval ships killed (murders, The 10th Legion; 52,500 CR fines paid at CD-71 123), paid 7 Dec 12:24 | 4.13 | Shui Wei Sector VT-R b4-5 | ✔ 8 / 8 | 4,800 |
| 10 | Recover cargo in **Shui Wei Sector VT-R b4-5** — 10 research-operation containers (black boxes, personal effects, wreckage), delivered to **HIP 12766** (the screen shows 0 / 0) — 3 black boxes, 9 wreckage, 3 cryo pods handed in at **Regiomontanus Holdings**, paid 7 Dec 10:34 (Rank 65) | 4.4 | Shui Wei Sector VT-R b4-5 | ✔ | 3,600 |

**Plan (3 Dec, three ships, three outings).** Spansh's Powerplay states lag behind the game (it
still showed Untup as Patreus Exploited, yet the game treated it as acquisition on 2 Dec):
check each named system's state in the galaxy map (Powerplay view) before flying there.

1. **Marco Polo — the home loop** (88 t, 68 ly; no limpets needed), rows 3, 4, 5, 7 —
   **8,400 merits**, ≈6 jumps: Medupe City → **Col 285 Sector XJ-O b20-4** (6.4 ly, Fortified,
   low security: 11 ship scans at the nav beacon — ship scans alone are enough, as on 28 Nov
   without a wake scanner) → **Purungurawn** (2 megaships) → **Lambda-1 Tucanae** (4) →
   **Karsuki Ti** (5 megaships; at **West Market** collect 12 sealed contracts and buy 9 Karsuki
   Locusts: 21 t, too much for the Dart) → **Reddis** (contracts at **Chadbourne Station**,
   Locusts at **Olahus Port**, as on 28 Nov; 2 spare Croppers if a megaship is missing) →
   Cubeo. Megaship list from the journals (pre-tick): confirm on arrival.
2. **Dart — Shui Wei, the quiet jobs first**, rows 8 and 10 — **6,000 merits**: Medupe City →
   **Shui Wei Sector TY-R b4-6** (62.8 ly, 2 jumps): 9 holoscreens at **Moosey's Rest** (pad
   M, 1,444 ls — Lavigny-Duval screens, a relog after each hack, as on 29 Nov); then buy
   collector limpets → **Shui Wei Sector VT-R b4-5** (16.5 ly): Power emission signals, 10
   containers (the 20 t hold takes 10 containers + limpets once the recon limpets are spent) →
   **HIP 12766** (4.2 ly), **Regiomontanus Holdings** (Coriolis, 638 ls, shipyard).
   **Do the wrecks in VT-R b4-5 before any kill there:** kills in a Lavigny-Duval system are
   murders (card 4.13), and the police would then hunt the Dart during the salvage.
3. **Nemesis — Shui Wei, the combat**, rows 1, 2, 6, 9 — **17,600 merits**: transfer the
   Nemesis to **Regiomontanus Holdings, HIP 12766** while the Dart works (≈52 ly), swap there,
   then:
   - **Shui Wei Sector TY-R b4-6** (Aisling Exploited, Lavigny-Duval present, low security):
     259,283 CR of bounties (weapons-fire signals near the star beat the nav beacon, card 4.5;
     wanted rival ships count too, as at Gadagombiri).
   - **Shui Wei Sector VT-R b4-1** (acquisition, Lavigny-Duval present, low security, 14.6 ly
     from VT-R b4-5; outpost Theodorsen Arsenal): 9 rival kills and 193,876 CR of bounties at
     Power convoy / weapons-fire signals. Fallbacks: Shui Wei Sector XO-R b4-4 (15.4 ly from
     VT-R b4-5) or UT-R b4-0 (13.4 ly), same profile.
   - **Shui Wei Sector VT-R b4-5 last:** 8 Lavigny-Duval kills at Power convoy distress signals
     (17 Oct: two convoys in 15 min). Murders: Wanted with The 10th Legion, don't dock there.
     Back to HIP 12766 (4.2 ly) to swap and transfer home.

---

## 2. WEEKLY LOOP (generic)

- [ ] After the Thursday tick, read the 5 assignments in the Powerplay screen and map each one
      to a card (§4). An assignment with no matching card gets a new card.
- [ ] Weekly assignments are **optional bonus merits**: only the very first set after pledging
      (18 Sept, §4) gated rank progression. If one can't be done this week, skip it and put the
      time into a merit loop (§3) instead; everything counts toward rank.
- [ ] Group assignments by region and by hull; do the ship swaps at Medupe City in one go (all
      hulls are stored there, §2).
- [ ] Before picking a hull, check the pad size at every hand-in station (Clipper = large pad —
      see the Rescue card).
- [ ] If a bounty assignment is on the list and McQuinn is still locked, **don't redeem the
      vouchers** (see the Bounty card and Engineers).
- [ ] After each assignment, note the merits earned (round-number jumps in `PowerplayMerits`) and
      the time spent, then update the card's Stats line.
- [ ] Anything learned the hard way goes into the card's Pitfalls, not into a new paragraph.

---

## 3. MERIT LOOPS (between assignments)

*Moved from Phase 1 (§5.4). "Measure merits/h for each loop" is Checkpoint 1.*

**Rank 34 reached on 7 Nov** — the 3 Nov locker (73 Power data units) was handed in at Hale
Gateway on 4 Nov 19:00–19:01 (Rank 28 → 33 in 20 s), the Techno Defence malware assignment
finished the job. Merit loops now serve higher ranks and Navy-side goals, no deadline.

**Comparison, rough (assignment bonuses excluded; journal 1 Oct – 2 Nov):**

| Loop | Ship | Merits/h | Basis |
|---|---|---|---|
| **Power data raid, extraction settlement** | Dart + Maverick | **~15,000–16,500** — the best loop measured | 2 Nov evening: 41 downloads in 4 landings, 18:31 dock → 19:38 last lift-off (67 min), worth **18,360 merits** at hand-in rates. ~15,000/h counting the hand-in hop. Noon run: 33 downloads, 14,760 merits in 66 min (~13,400/h). Loop below, card 4.8 |
| PP trade (pyrophyllite) | The Brick | **~7,600** | 30 Sept, measured (below) |
| Megaship datalink scans | Dart | **~3,100**, **~4,300** at a steady pace | 8 paid scans × 468 in ~72 min; steady stretch 6 scans in 39 min (~6.5 min per megaship). The 2 unpaid scans in Cubeo cost ~10 min. Card 4.9 |
| Holoscreens (side income) | any + recon limpets | ~126 per hack, ~1 min each | 3 hacks, 1 Oct. Cards 4.6/4.7 |
| PP mining, Platinum / LTD hotspot | Astroforge (110 t) | **~7,700–11,500 per hold** (estimate) — hours per hold not yet measured | `tools/pp_mining_routes.py`, 21 Oct: HIP 5700 Platinum 3× (sell Kaiser's Journey, price 240 days old — check in game); Reddis LTD (Olahus Port, fresh price, demand 2,268 t). Formula exact, 1 Oct |
| Rival Power kills | Nemesis | **~5,000–6,000** while fighting | 11 kills × ≈230 in two 15-min visits, Shui Wei Sector VT-R b4-5, 17 Oct. Murders pile up in that system. Card 4.13 |
| Holoscreens, Aisling system with rivals | any + recon limpets | **~3,800** | Khepri, 7 × 126 in 13 min, no fines, 13 Oct. Card 4.7 |
| Massacre stacks | Nemesis | ~1,700 (+7 per scan) — but ≈50M CR/h and Navy progress | Osane, 16–17 Oct |
| Power data raids, rival-held systems (classified hunt) | Nemesis / Dart + Maverick | **≈4,000–5,000** over whole sessions | 15–16 Nov around Sorbago: ≈46,000 merits of Power data in ≈11 h played (travel, relogs, malware landings included). Fresh data from a rival Exploited system pays **435** (association/political) and **290** (other types) — less than the 540/360 for unoccupied-system data. Card 4.8 |
| Altruism donations | any | **57 merits per 1M CR** (43 per 750k) — buys merits, ≈17.5M CR per 1,000 | Hencke Orbital, 12 and 14 Nov. Was ~88 per 1M on 30 Sept |
| Conflict zones (CG bonds) | Nemesis | **0** — kill bonds pay no merits, even in a contested system | Sorbago (Torval Exploited, Aisling present), 37 bonds, 13–14 Nov |

**Route check, 21 Oct** (`pp_trade_routes.py --ref Cubeo --radius 25 --cargo 758 --mode reinforce`,
markets ≤ 3 days old): **cobalt** is the loop — huge stocks, so buying barely moves the price.
- Bainbridge Orbital (Lambda-1 Tucanae, 2,702) → Borrelly Hub (Purungurawn, 15,570), **1.4 ly**,
  ~1,393 merits per hold; stock 407,651 t.
- Kristina Queen (ICZ EG-O b6-2, 2,787) → Dayuan Vista (Tucanae Sector YZ-X b1-1, 16,008),
  5.5 ly, ~1,431 merits; stock 4.3M t.
- ✔ **Pyrophyllite, Temple Works (HIP 5623) → Spitzer Gateway (Col 285 Sector WO-O b20-1),
  7.8 ly — the best loop measured so far.** Flown 21 Oct, 3 holds of 758 t (14:57–15:24): bought
  10,394 → 10,384 → 10,375 CR, sold ~28,435 → **1,642 / 1,643 / 1,644 merits** and 13.7M CR
  profit per hold. **One round trip ≈ 11.5 min → ~8,600 merits/h and ~71M CR/h.** Spansh
  showed only 2,321 t of stock, yet the price didn't rise after 2,274 t bought — the stock seems
  to regenerate between trips (Tonton Marcel's observation). Formula exact on all three sales.
  Keep watching the buy price: if it climbs above ~13,000, the margin over the 40 % line shrinks.
- Alternate the two cobalt buyers so neither sale price sinks.

**Since 2 Nov, the Power data raid is the best loop, about 2× The Brick's trade.** The Brick
remains the credit engine (~70M CR/h, against nothing but fines for the raid). The other Dart
loops are still worth running when an assignment pays for the same work, since the assignment
bonus is added on top.

- [~] **Power data raid at Ferenczi-houlden Extraction Exchange** (Crucis Sector OY-R b4-4 C 3,
      unoccupied; hand-in at Hale Gateway, Tripitaka, ~5 min away). Measured 2 Nov (journal):
  - **Run:** dock on the settlement's own pad. **First switch the settlement's alarms off and
    its authorisation scans off** (one level-3 clone to reach the switches): every building then
    opens with no more credentials to steal. Then walk the **8 data ports, about 10 units per
    landing**, in ~12 min on foot, lift off and come straight back. Building-by-building route:
    `On-Foot.md` §5.1. This replaces the old grab-and-run method
    (jump to one port, download, alarm, escape to the ship), which made only ~2,100–2,800
    merits/h on 1 and 21 Oct (card 4.11 Stats). Each landing takes
    ~17 min including the flight; the settlement is fresh again after the hop. Hand everything
    in once per session: the hand-in pays per unit, so there's nothing to gain by going often.
  - **Values per unit at Hale Gateway** (2 Nov 13:18, five hand-ins): association and political
    **540**; industrial, research and classified **360**. A download averages **≈450
    merits** at this site's mix (card 4.8 table).
  - **Costs:** a few `onFoot_dataTransfer` / `failureToSubmitToPolice` fines of 500 CR per
    session (2 Nov noon: 1; 3 Nov: 1). Paid at the station, nothing more.
  - **Upgrade lever:** if the backpack filling up is what ends each landing, the heist Maverick's
    **Extra Backpack Capacity** (`On-Foot.md` §2.1, slot 1) raises this rate directly.
  - **Stats:** 3 measured runs · 2 Nov noon: 33 downloads, 3 landings, ~13,400/h · 2 Nov evening:
    41 downloads, 4 landings, **~16,400/h** (on foot and flying only, no hand-in) · 3 Nov: 20
    downloads in 2 landings, 18:32–19:15 (9,180 merits, ~12,800/h). The projected rates held:
    the 4 Nov hand-in paid 360 / 540 per unit as planned.
  - **Second site, military: Techno Defence Facility** (Tucanae Sector BV-X b1-1, unoccupied,
    6–8 Nov): **5–7 Power data per landing** (52 in 9 landings) instead of ~10 — 5 data ports
    only, more guards. But **17 % classified** (card 4.8). Values identical at Medupe City and
    Wababa (360 / 540). Route: `On-Foot.md` §5.4.

- [x] PP trade with The Brick: high-margin sales in the targeted Aisling systems — **measured
      30 Sept: ~7,600 merits/h, ~64M CR/h** (pyrophyllite loop, benchmark in
      `In-Game Operations.md` Checkpoint 1).
  - **Rules** (community guides, matched by our 29 Sept journal): sale must make **≥ 40% profit**.
    - *Reinforcement system* (any Aisling-controlled system, incl. Exploited): goods can come
      from anywhere. ✔ paid at Col 285 Sector YA-K b23-10.
    - *Acquisition system* (Unoccupied): goods must be **bought in an Aisling Fortified system
      within 20 ly or a Stronghold within 30 ly**. Goods from an *Exploited* system don't count.
      ✘ Our medicines (bought at YA-K b23-10, Exploited) paid **0 merits** at ZA-K b23-1, five
      sales in a row.
  - **Sell the whole hold in one sale** (answered by split test C): merits are linear in
    tonnage and rounded down per sale, so small lots only lose merits. **Demand must cover
    the load** — check it in-game before buying (the route finder filters on Spansh demand).
  - **Formula — not settled; merits follow the credit profit of each sale.** The community
    formula (0.375 × √profit, Inara guide) is ~10× too high today (trade nerf). Journal data:

    | Date | Sale (one transaction) | Where it was sold | Profit | Merits |
    |---|---|---|---|---|
    | 29 Sept | cobalt 16 t | YA-K b23-10 (**Exploited**) | 62,896 | 9 |
    | 29 Sept | uraninite 20 t | YA-K b23-10 (**Exploited**) | 46,400 | 5 |
    | 30 Sept | water 758 t, +2,278% | Fefra's Legacy (**acquisition**) | 466,170 | 22 |
    | 30 Sept | catalysers 10 t, +57% | Fefra's Legacy (acquisition) | 12,920 | 0 |
    | 30 Sept | silver 10 t, +42% | The Knight's Watch, HIP 3254 (**Stronghold**) | 146,250 | 0 |
    | 30 Sept | agronomic treatment 758 t, +45% | Chelomey Orbital, Cubeo (**Stronghold**) | 877,764 | **0** |
    | 30 Sept | **A**: silver 758 t, +41.7% | Flettner Ring, Primi (**Fortified**) | 10,626,402 | **67** |
    | 30 Sept | **B**: lepidolite 758 t, +232% | Ackerman's Folly, Luphis (**Exploited**) | 626,866 | **80** |
    | 30 Sept | **C** (split test): silver 1 / 5 / 10 / 25 / 50 / 667 t, +41.7% | Flettner Ring, Primi (Fortified) — **demand only 64 t** | 14,019 CR/t | 0 / 0 / 0 / **2** / **4** / **59** (seen in the login total) |
    | 30 Sept | **D**: cryolite 758 t, +189% | Kurosawa Gateway, Tucanae Sector UT-Z b5 (Fortified) | 14,148,070 | **1,740** |
    | 30 Sept | cryolite 758 t, +178% (bought 10,217) | Kurosawa Gateway (Fortified) | 13,799,390 | **1,669** |
    | 30 Sept | silver 758 t, +45%, demand 4,023 t | Kurosawa Gateway (Fortified) | 11,537,518 | **209** |
    | 30 Sept | cryolite 758 t, +149% (bought 11,345) | Kurosawa Gateway (Fortified) | 12,817,780 | **1,462** |

    **✔ Formula — exact on 13 of 14 sales (the 14th, acquisition, is 1 off):**

    > **merits = floor( tons × (sell − 1.4 × buy) × 156 / 1,000,000 )**
    > into Exploited or Fortified systems; ~**48** instead of 156 into an acquisition system.

    **Only the profit above the 40% line counts.** Silver at +45% leaves ~1,770 CR/t above
    the line (209 merits for 11.5M CR profit); cryolite at +190% leaves ~14,700 CR/t
    (1,740 merits for 14.1M CR). It's neither the material nor demand: the old
    "low-demand penalty" was just silver's thin margin (demand 4,023 t at Kurosawa paid
    the same low rate). Rounded down per sale → **sell the whole hold at once**.
    **Buying pushes the price up**: cryolite went 9,859 → 10,217 → 11,345 at Gottlob Frege
    over three runs, and the merits fell 1,740 → 1,669 → 1,462. Rotate goods.
    **Best trade:** high margin (well above 40%) × high price per tonne × full hold.
    Route finder uses the formula (`tools/pp_trade_routes.py`).

    ✘ **Credit profit does not drive merits**: B made 17× less profit than A and earned more.
    ✘ Both models tried so far (√profit, profit-linear) and "tons × margin" are dead.
    A full Type-9 hold sold in one go earns only **~70–80 merits** whatever the profit —
    consistent with player reports of **diminishing returns per sale** (merits per tonne drop
    as the lot grows; some split sales down to 1 t). Next test: split a hold into rising lots.
  - **Demand ≥ 4× the load**, or the price crashes: Luphis showed 6,046 CR on Spansh, paid
    1,184 CR for 758 t. The route finder flags such legs `LOW DEMAND`.
  - **Strongholds paid nothing** for 40%+ trade, twice (incl. 878k CR profit). **Fortified
    pays** (A), Exploited pays (B, 29 Sept), acquisition pays (water).
  - **No fleet carriers** (buy or sell): owner-set prices, and carrier goods reportedly
    earn no merits. The route finder now skips them.
  - **Route finder:** `python tools/pp_trade_routes.py` (Spansh data; defaults to the current
    system and ship cargo from the journal; `--radius`, `--max-age`, `--mode reinforce|acquire`,
    `--cargo`, `--pad M`, `--hubs LY` for acquisition around nearby Fortified/Stronghold hubs,
    `--skip-states` default `Stronghold`, fleet carriers skipped). Ranks merit legs ≥40% by
    profit, flags `LOW DEMAND`, no merit estimate (formula unknown); plus the best return leg.
  - **The 40% gate is strict**: palladium, Type-9, 29 Sept (ZA-K 47,138 → YA-K 59,250, +25.7%),
    668 t sold for 8.1M CR profit → **0 merits**. Check `(sell − buy) / buy ≥ 0.40` before
    loading.
  - Asp (20 t) measurement, 29 Sept: 14 merits for ~30 min → **~30 merits/h**. Not worth it in
    the Asp; retry with the Type-9 (moved to YA-K b23-10 the same evening).
- [ ] PP mining with Astroforge: mine and sell in the same reinforcement system.
  - **✔ Formula — exact on all 10 mined-goods sales (1 Oct, journal):**

    > **merits = floor( sale value / 2,560 )** — about **391 merits per 1M CR** of sale

    | Sale | Where | Value (CR) | Merits |
    |---|---|---|---|
    | silver 17 t | Kaiser's Journey, HIP 5700 (**Stronghold**) | 832,235 | 325 |
    | gold 2 t | Kaiser's Journey (Stronghold) | 111,532 | 43 |
    | coltan 5 t / praseodymium 3 t | Kaiser's Journey (Stronghold) | 19,610 / 15,999 | 7 / 6 |
    | tritium 5 t | Noel Station, ICZ DG-O b6-3 (**Exploited**) | 269,460 | 105 |
    | H₂O₂ 5 t / methane clathrate 9 t / LiOH 2 t | Noel Station (Exploited) | 16,060 / 15,102 / 11,522 | 6 / 5 / 4 |
    | water 3 t, liquid oxygen 1 t, lepidolite 2 t | both | < 2,560 each | 0 |

    **Strongholds pay for mining**, unlike trade, at the same rate as Exploited. Mined goods have
    no purchase price, so the whole sale counts: 2.5× the trade rate (156 per 1M CR of profit
    above the 40% line). Rounded down per sale, so sell each commodity in one go.
    **A full hold of Platinum (~110 t × ~267k) ≈ 29M CR ≈ 11,000 merits; LTD (~198k) ≈ 8,500.**
  - **Spot finder:** `python tools/pp_mining_routes.py --cargo 110` (Spansh: ring hotspots,
    reserves, Power state, best in-system buyer, laser-minable minerals only, merits per hold
    from the formula above). Set `--cargo` to the hold minus the limpets.
  - **Best spot: HIP 5700** (Stronghold, 13 ly from Cubeo). Platinum **3× hotspot** in the
    A 2 A Ring (2,073 ls), sold at Kaiser's Journey (2,038 ls, next to the ring). Spansh's
    Platinum price there (267k, demand 551 t) is 220 days old: check it in game. Backups: ICZ
    DG-O b6-3 (Pristine icy ring, LTD hotspot, Noel Station next to it); Daibo (Platinum 4×,
    43.6 ly, but only 124 t demand).
  - **Fit:** mining lasers only exist in sizes 1 and 2 (no large ones). Upgrade the 2× 2D to
    **2× 2B**, the best available. The large hardpoints keep their weapons. Limpets take part of
    the 128 t.

**PP mining run — how to hit the hotspot** (lesson of 1 Oct):
- [ ] Before the session: buy limpets, then check the station's real price and demand for the
      target mineral.
- [ ] **Map the ring with the Detailed Surface Scanner** (probes on the ring). Hotspots only
      appear on the ring once it's mapped.
- [ ] Target the hotspot marker and drop **into** it. Not into a Resource Extraction Site: on
      1 Oct the drop in HIP 5700 was into a Hazardous RES, and the ring at Noel Station was never
      mapped. Result: 61 asteroids prospected, **no Platinum, no LTD** (silver, gold, osmium,
      tritium…).
- [ ] Prospect; only mine asteroids with a good share of the target mineral (e.g. Platinum
      ≥ 20–25 %). Skip the rest.
- [ ] Sell each commodity in one go at the in-system station.
- **Stats:** 1 session · 1 Oct, without hotspots: HIP 5700 19:08–19:34 (29 t, **381 merits**,
  ~880/h) and ICZ DG-O b6-3 19:52–20:14 (25 t, **120 merits**). Real hotspot rate still to
  measure.
- [ ] Light PP combat with Pacifier: Low RES in the reinforcement system. **Do not redeem the
      bounty vouchers this time** — carry them to Wolf 397 (Trophy Camp) once past 100k CR
      instead, for McQuinn's unlock donation (Engineers). **Expect this to be slow toward
      the 100k figure**: Low RES was chosen here for safety (Novice rank, survival-first per §2),
      not bounty density — "easier targets, lower payouts," and local security often kills wanted
      NPCs before you reach them. Treat the first session as a real data point (matches
      Checkpoint 1's "measure it" approach) rather than assuming a quick errand. If it's too slow
      and the Pacifier's shield/boosters are holding up, step up to a **regular RES** (not
      Hazardous — no security cover there, and the Pacifier isn't G3-engineered yet) for faster
      bounty income.

---

## 4. MISSION TYPE CARDS

*Seeded from the five gating missions of 18 September 2026 (`In-Game Operations.md` §4 keeps the
day's log and story material). One card per mission type; always generic, never ticked for a
specific week — the week's progress lives in §1.*

### 4.1 Rare material → unexploited system

- **Recognise it:** deliver a rare commodity to a system no Power holds (unoccupied).
- **Ship:** any hull with enough cargo (18 Sept: Asp).
- **Run:**
  - [ ] Find the rare commodity's source market.
  - [ ] Buy the required quantity.
  - [ ] Fly to the target system and deliver.
- **Pitfalls:** none met so far.
- **No rare-goods data on Spansh or EDSM** (checked 22 Nov: West Market's Karsuki Locusts are
  missing from both): look the source up on Inara, then plan with
  `python tools/pp_week.py --rare-source "<system>"` — it puts the source before the sale.
  Every rare's origin station is in EDCD's `rare_commodity.csv` (GitHub, FDevIDs) by MarketID.
- **Stock can be zero:** Aganippe Rush (Julian Market, Aganippe) had **no supply** on 22 Nov.
  Keep a second source in reserve.
- **Near LHS 378 / LP 684-17:** **Eranin Pearl Whisky**, Azeban City, Eranin (Coriolis, 294 ls)
  — 12 bought at 2,310 CR, 22 Nov. Other close sources with a short supercruise: Pavonis Ear
  Grubs (Delta Pavonis, 195 ls), Indi Bourbon (Epsilon Indi, 143 ls), Altairian Skin (Altair,
  666 ls).
- **Cargo follows a hull swap** at the shipyard, up to the smaller hold (22 Nov: 12 rares from
  the Marco Polo into the Nemesis's 12 t) — rares and bounties in one trip with the combat hull.
- **Shortcut:** it has been **Karsuki Locusts every time** (18× at West Market, Karsuki Ti, 915 CR)
  — go straight there. HIP 7311 (Fan Base) is one jump away and sells them at a small profit.
- **Stats:** 6 runs · +3,600 merits (+2,000 for the "sell in Aisling systems" variant) · last:
  28 Nov, **Karsuki Ti** (West Market, 10 Locusts at 915) → **Olahus Port, Reddis** (944 each),
  **+2,000** at 15:02, Dart, with the sealed-contract run. 22 Nov, **Eranin** (12 Pearl Whisky at 2,310) → **Planck Horizons, LP 684-17** (2,541 each),
  carried in the Nemesis with the bounty run — **+3,600** at 20:47, Rank 55. 20 Nov, **Karsuki Ti** (9 Locusts at 732) → **Tsiolkovsky Ring, Fire Fade** (Stronghold,
  1,210 each), bought 13:24, paid 13:51 — **+2,000**, between donation stops. 12 Oct, **Karsuki Ti** (West Market) →
  **HIP 7311** (Fan Base, unoccupied), bought 23:48, sold 23:56 — ~18 min from Grushin
  Prospect. 1 Oct: → Tucanae Sector WO-Z b0 (Fefra's Legacy), ~20 min. 18 Sept: → HIP 7311, ~12 min.

### 4.2 Ship scans, reinforcement

- **Recognise it:** scan in an Aisling system that needs reinforcing (nav beacon scan).
- **Ship:** combat hull (18 Sept: Pacifier).
- **Run:**
  - [ ] Check the power distribution priorities before going in (open task, §5.1).
  - [ ] Drop at the nav beacon, do the scan, leave.
- **Pitfalls:** pirates thick around the beacon at **HIP 3254** (Aisling Stronghold, heavy
  undermining). Second visit that day: shields dropped, hull down to 79.9%, lost power mid-fight
  — escaped on the Clipper's speed.
- **Easy in passing:** every ship targeted in an Aisling system pays **+7 merits** per scan, so
  any combat session there fills this assignment without trying (16 Oct, Osane massacre stack).
- **Stats:** 4 runs · +2,000 merits each · last: 28 Nov, **Karsuki Ti** — 12 ship and wake scans
  (+7 each), paid 14:42, Dart, Rank 57. 22 Nov, **LHS 378** ("ships and wakes in a
  named system" variant) — 6 ships targeted at the nav beacon, 2 more at McCoy Platform, paid
  18:15, **4 min**; handed in by itself (no Power contact visit). 16 Oct, **Osane** (Stronghold), during the
  massacre stack — paid 01:36. 18 Sept: HIP 3254 — scan done 11:18 (visit 11:12–11:24).

### 4.3 Aisling Programme → undermine an exploited system

- **Recognise it:** carry Aisling promotional materials to a system another Power exploits.
- **Ship:** any hull with a small cargo hold (18 Sept: Pacifier).
- **Run:**
  - [ ] Collect `aislingpromotionalmaterials` at Cubeo (15× on 18 Sept).
  - [ ] Fly to the target system and deliver.
- **Pitfalls:** none met so far — "easy."
- **Variant — Aisling press dossiers → acquisition system (30 Oct):** collect
  `aislingmediamaterials` ("Dossiers de presse d'Aisling", 10 at Medupe City) and deliver them in
  an **unoccupied** system: Martinez City, Col 285 Sector AV-M b21-0, one jump — 7 min, +3,600.
- **Stats:** 3 runs · +3,600 merits each · last: 29–30 Nov, 10 programmes collected at Bessel Dock,
  **Munshin** (Stronghold) → **Artsutanov Station, Jumuzgo** (undermining), paid 30 Nov 21:45,
  Dart. 30 Oct, Medupe City → **Martinez City** (Col 285
  Sector AV-M b21-0), 15:31–15:38. 18 Sept: **Vargerson** (Browncoat Refuge; exploited by
  A. Lavigny-Duval + Aisling) — collected 12:03, delivered 12:21, ~18 min. Route out via Ehlanda /
  Gliese 54.3 / Tehuenef, back via HIP 6616 / Kaukamal / Hernovacle.

### 4.4 Rescue — wreckage / black boxes

*How it works (moved verbatim from the 18 Sept log, §4):*

**Rescue mission — how it actually works (no in-game briefing says this plainly):**
- There is **no mission board entry** — not from minor factions, not from the Imperial contact. It
  is wreckage collected in space and handed in.
- Go to a system **exploited by Aisling** where other Powers are more likely to contest it; use
  the **FSS** to find signal sources of Power-ship wreckage there.
- Recover the items with **collector limpets**; take care with **black boxes** — the authorities
  jump in quickly to check on arrivals.
- **Hand-in must be to the Imperial contact in the same system** where the items were found.
  Hansteen Depot has **no large pad**: the Clipper (large) cannot dock, so the Asp is the right
  hull for this job. Fitted for it 18:32–18:35 (collector limpet controller 3A, §2).

- **Ship:** a medium-pad hull with collector limpets (18 Sept: Asp — the Clipper couldn't dock
  at Hansteen Depot).
- **Run:**
  - [ ] Collector limpet controller fitted, limpets bought.
  - [ ] Check the hand-in station's pad size before choosing the hull.
  - [ ] FSS for Power-ship wreckage signal sources.
  - [ ] Collect; watch for authorities arriving when black boxes are aboard.
  - [ ] Hand in to the Imperial contact **in the same system**.
- **Pitfalls:**
  - **Check the distance before accepting the trip.** 13 Oct, Alpha Centauri (Aisling
    Stronghold, six Powers present): two salvageable-wreckage signals, but ≈800,000 Ls from the
    arrival star — limpets bought at al-Din Prospect (00:18), then given up. A 2,800-merit
    assignment isn't worth a long supercruise; skip it that week (§2).
- **Quick version (25 Oct):** in an **Aisling Exploited** system with a station, drop on the
  **"Power wreckage signature"** signals (*Signature d'épave de puissance*), collect with limpets,
  hand in at the same system's station (`SearchAndRescue`). Col 285 Sector WO-O b20-1: three
  signals, 4 occupied escape pods + 8 wreckage components + 3 black boxes, handed in at **Spitzer
  Gateway** — **15 min**. It's the pyrophyllite loop's sell station (§3): do both together.
- **Power emission drops are the source** (20 Nov): each `$USS_Type_PowerEmissions;` signal
  holds black boxes, wreckage and escape pods for collection limpets — sometimes guarded (HR 5632,
  threat 4: shields down, a reboot-repair). Every item also pays PP merits at hand-in (228–520
  per batch), assignment or not.
- **Stats:** 5 assignments · +2,800 merits (undermining variant: **+3,600**, hand-in in a friendly
  system) · last: 29–30 Nov, Dart (20 t hold — pods jettisoned when full): **HIP 7869** →
  Malvern Dock, same system, +2,800 (29 Nov 22:11); **Jumuzgo** (rival) → **Abe Dock,
  Shapsugabus**, +3,600 (30 Nov 22:34) — what was sold at Vess Hub in Jumuzgo itself paid credits
  only. 20 Nov, **HR 5632** (Fortified) — four
  emission drops in the Nemesis (collection limpets), handed in at **Roentgen Orbital** 17:03:
  2 black boxes, 6 wreckage, 6 pods. Earlier the same day, a HIP 3254 drop (handed in at Kessel
  Platform, +982 merits) and a first HR 5632 one (handed in at Hale Gateway, Tripitaka) did not
  complete it (unconfirmed why: too few items, or the wrong system type). 25 Oct, Col 285 Sector WO-O b20-1 →
  Spitzer Gateway, 21:43–21:58. 18 Sept:
  **Lambda Hydri** (Hansteen Depot, pop. 2,490, exploited) — Clipper first pass 18:01, Asp from
  18:38.

### 4.5 Bounty hunting, reinforced system

- **Recognise it:** kill wanted ships in an Aisling system being reinforced.
- **Ship:** combat hull (18 Sept: Pacifier).
- **Run:**
  - [ ] Go to the nav beacon; scan ships to find the wanted pilots.
  - [ ] Kill and collect the vouchers.
  - [ ] **While McQuinn is still locked:** keep the vouchers unclaimed for her unlock donation
        (Engineers) — don't redeem them at a station.
- **Pitfalls:** none met so far — "easier than expected."
- **Weapons-fire signals beat the nav beacon** (22 Nov, **LP 684-17**, unoccupied, low
  security): three `$USS_Type_WeaponsFire;` drops (threat 1) near the star, one wanted ship each
  — Diamondback 71,348, Eagle 49,329, **Krait Mk II 477,392 CR**. The 357,941 CR target was met
  in **5 min** (20:51–20:56). Vouchers count when earned.
- **Acquisition variant, a lead to test: Resource Extraction Sites.** The nav beacon and the
  megaships of acquisition systems showed no wanted ships on 7 Dec (Mandu: five ships scanned
  at the megaship, all clean, no pirate attack). Two acquisition systems on that route, both with
  Aisling present, have extraction sites, the classic pirate spawn:
  - **9 G. Carinae** (high security): 2 hazardous, 1 high, 1 low, 1 normal
  - **V463 Carinae** (low security): 3 normal, 1 low

  In the journal they show as `$MULTIPLAYER_SCENARIO14/77/78/79_TITLE;` = normal / low / high /
  hazardous. For scale: the wanted ships at LTT 1289 paid 161–678k CR each (7 Dec), so the
  193,876 CR row of the 3 Dec week could take one to three kills.
- **Stats:** 2 runs · +3,200 / **+4,800** merits · last: 22 Nov, **LP 684-17** (named-system
  variant, 357,941 CR) — Nemesis, 3 kills, paid 20:56. 18 Sept, **Chinovane** (pop. 2,133, exploited) — nav
  beacon, 19:42–19:48, ~6 min.

### 4.6 Holoscreens, rival system

- **Recognise it:** hack holoscreens at a station in a system **another Power controls** (the
  screens show that Power's adverts).
- **Ship:** any hull with a **recon limpet controller** and recon limpets.
- **Run:**
  - [ ] Pick a system controlled by another Power, next to Aisling's border.
  - [ ] Drop at the station, target a holoscreen, launch a recon limpet (+merits per hack).
  - [ ] Back to supercruise, drop again: the screens reset, hack them again. Repeat until the
        assignment pays out.
- **Pitfalls:**
  - Every screen can be selected in these systems — "easy."
  - **Each hack is a crime:** `stationTamperingMinor`, **2,000 CR fine** to the station's
    faction (9 fines at Chinga, 13 Oct; 11 on 25 Sept). Cheap, but pay them before docking there.
  - Hacks in an **Aisling** system don't count for this one: 7 hacks at Newton Port (Khepri,
    13 Oct 00:55–01:08) paid 126 merits each but no assignment payout — that's card 4.7.
  - **Stay out of the station's guns** (8 Nov, Chinga): after two hacks at Wilson Stop, the
    Dart — which had left the station to hack its screen — was **destroyed by the station
    itself** (17:46). Hack from a distance, outside the no-fire zone, and fly a cheap hull: the
    Dart's rebuy is why it flies these jobs. The two hacks before the death still counted.
  - Fines vary by station: 2,000 CR at Chinga, **1,000 CR** in HIP 95350 (Torval).
- **Unoccupied variant (25 Oct):** the assignment can name an **unoccupied** system instead —
  same method. ICZ OX-U c2-15, Bowen Beacon: 12 hacks in 4 drops of 3, 126 merits each, paid on
  the 12th. ⚠ The fines (2,000 CR each) went to **Nexus Heavy Industries** — a Cubeo faction
  you donate to for Navy rank. Check who owns the station before hacking. Same again 13–14 Nov:
  the Dalgarno Colony fines went to **Magnates of Cemiess**, a faction she donated to that
  same week.
- **The Nemesis can fly it** (13–14 Nov): recon limpet controller 3E + a 16 t rack swapped in for
  two module reinforcements, in minutes at Hencke Orbital. Two screens per drop at Dalgarno
  Colony, no trouble from the station — the cheap-hull rule matters most at stations with
  aggressive guns (Wilson Stop).
- **Docking with fines is fine** (22 Nov, Avicenna Hub): docked straight after the hacks and paid
  them at the station (12,400 CR), no trouble.
- **Stats:** 6 assignments · +4,800 merits each · last: 22 Nov, **Ao** (Archer Fortified;
  "undermining systems" variant), **Avicenna Hub** — 8 screens per drop, 12 hacks × 48 in 2
  drops, 17:52–18:05, ~13 min, **paid on the 11th** (18:04, Rank 54); fines 12 × 1,000 + 400
  (loitering) to Bollwerk Mercenary Corporate, paid on docking. 13–14 Nov, **Sorbago** (Torval
  Exploited; Aisling present), **Dalgarno Colony** — 10 hacks × 67 in 5 drops of 2, ≈11 min in
  all (13 Nov 22:40–22:46, 14 Nov 14:14–14:17), **paid on the 9th**; 10 × 1,000 CR fines.
  8 Nov, **Chinga** (Wilson Stop, 2 hacks ×
  67, then the Dart destroyed) and **HIP 95350** (Torval Stronghold; Aisling present) — 6 hacks
  × 48, paid on the 6th there (18:07), 17:46–18:07. 25 Oct, **ICZ OX-U c2-15** (unoccupied),
  21:27–21:41, ~14 min. 13 Oct: **Chinga** (Lavigny-Duval,
  Fortified), Wilson Stop — 9 limpets, 8 paid hacks × 67, 01:38–01:48, ~10 min (3 drops of 3). 25 Sept: Shui Wei
  Sector VT-R b4-5 (Lavigny-Duval, Exploited), Lounge Reach — 14 × 86, ~20 min.

### 4.7 Holoscreens, reinforcement

- **Recognise it:** hack holoscreens in an **Aisling system** that needs reinforcing.
- **Ship:** any hull with a **recon limpet controller** and recon limpets.
- **What to look for (the tricky part):** in your own system you can only hack a screen that
  **another Power has already hijacked** — a screen showing Aisling cannot even be selected.
  Hijacked screens are only found where rivals are active:
  - [ ] An Aisling system **on the border**, whose `Powers` list (journal `FSDJump`, or the
        system panel) names **several other Powers**. Amaneque had four.
  - [ ] Marked as a **priority system for reinforcement** in the Powerplay screen (active
        undermining).
  - [ ] High undermining alone is **not** enough: HIP 5700 (Stronghold, 20,526 undermining) and
        Wababa list only Aisling — no screen could be selected there.
- **Run:**
  - [ ] Drop at the station, check every screen; the selectable ones are the hijacked ones.
  - [ ] Recon limpet on it (+merits per hack).
  - [ ] Back to supercruise, drop again: the screen shows the rival's adverts again — one screen
        is enough for the whole assignment.
  - [ ] **Faster: relog instead of the supercruise loop** (22 Nov, LHS 378) — back to the main
        menu and reload at the station: the screen is hijacked again on load. **One hack every
        ~1 min 25 s** (11 in 14 min).
- **Pitfalls:**
  - A day lost searching Aisling-only systems (25 Sept) before finding the rule above.
  - Merits per hack dropped from 100 (25 Sept) to 65 (26 Sept) — reason unconfirmed (maybe the
    system's reinforcement going up).
  - Another system that fits the rule: **Khepri** (Exploited; Lavigny-Duval, Mahon, Grom
    present), Newton Port — 7 hacks × **126 merits** on 13 Oct (00:55–01:08), no fines. Good
    loose merits even when this isn't the week's assignment.
  - **One screen in the whole system is common** (22 Nov, **LHS 378**, Exploited; Mahon, Winters,
    Grom, Archer present): McCoy Platform had none, Ericsson Beacon a single one (Mahon). Use
    the relog loop above rather than eleven drops.
- **Stats:** 4 assignments · +2,400 merits each · last: 29 Nov, **Moosey's Rest, Shui Wei Sector
  TY-R b4-6** (Lavigny-Duval screens) — 8 hacks × 100, a relog after each, 22:52–23:02, Dart.
  22 Nov, **LHS 378**, Ericsson Beacon —
  11 hacks × 65 on one Mahon screen by relogging, 18:19–18:33, ~14 min, **no fines**, paid
  18:33. 26 Oct, **Amaneque** again (Gilliland
  Colony) — 8 hacks, one per drop, 11:17–11:31, ~14 min, **no fines**. First: +2,400 (+ 5 × 100 and 7 × 65 per hack), 25–26 Sept,
  **Amaneque** (Aisling, Exploited; Lavigny-Duval, Mahon, Torval also present), Gilliland Colony
  (outpost) — completed 26 Sept 09:18.

### 4.8 Power classified data (settlement data ports)

*✔ First completed 4 Nov 2026 (12 units, +5,600).*

- **Recognise it:** download **Power classified data** at settlement data ports and hand it in.
- **Ship / suit:** any ship that can land near the settlement; on-foot suit and a tool to open
  the data ports.
- **What to look for (the tricky part):** the assignment says **download in a reinforcement
  system and deliver in the same system** (an Aisling system being reinforced).
  - **Undermining variant (12 Nov week):** "dans des systèmes undermining" — download in any
    system **controlled by a rival Power**, hand in to a Power contact in a **friendly** system.
    10 units, +5,600. Sorbago (Torval Exploited) counts: 1 unit from Dias's Territory, handed in
    at Crossfield Market, **Marki** (Aisling Stronghold, two jumps), 15 Nov. **No range limit:**
    3 units from **LPM 26** (Yuri Grom Exploited), several jumps from Marki, counted too
    (16 Nov). Any rival-held system will do.
  - [ ] Settlement type does **not** seem to decide it: players report classified data drops
        **at random from any type of settlement data port**, with a low chance (Steam thread,
        not confirmed by Frontier). Our own results agree: tourism, industrial, agricultural and
        military settlements all gave only the common data types (see Pitfalls).
  - [ ] So it is a **volume game**: open as many data ports as possible in one reinforcement
        system, and hand in the common data as you go (it pays merits too, see Stats).
  - [ ] Faster ways to open many ports: "restore power" / "power up" missions at abandoned
        settlements (one player got classified data this way) — **untested here**; and
        settlements in anarchy systems — ✔ **worked once** (29 Sept, see Stats).
  - [ ] Pair it with an on-foot massacre mission against the same settlement's faction: you
        clear the guards anyway, then open the ports in peace (29 Sept, Sarana).
- **Run:**
  - [ ] Land, find the data ports, download.
  - [ ] Check the backpack for `powerclassifieddata` before leaving.
  - [ ] Hand in at the Power contact **in the same system**.
- **Pitfalls:**
  - 25 Sept — settlements in Aisling-controlled systems gave only the other Power data types
    (association, industrial, political); never classified:
    - Sasaki Tourism Lodge (Wababa, Stronghold, tourism)
    - Sar Metallurgic Complex (Aisoci, Fortified)
    - Almeida-Vega Agricultural (ICZ ZZ-P b5-4, Exploited)
  - 26 Sept 09:23 — `dockingMinorTresspass` fine (400 CR) on touchdown at Aoki Astrophysics
    Expedition: land on the pad or outside the settlement's no-landing zone.
  - 26 Sept — Aoki Astrophysics Expedition and Dashkevych's Astrophysics (Amaneque, high-tech):
    the journal shows no data downloaded at either.
  - 27 Sept — **Gabraceni** (Stronghold, heavily undermined): about 20 downloads, none
    classified (and no research data either). Settlements: Sklyarenko's Edge (tourism,
    3 passes), Hammond Military Site (military), Pidgaiko's Joy (tourism).
  - 30–31 Oct — **Baker's Plantation** (Crucis Sector OY-R b4-4 C 2, agricultural; the system
    is named by the assignment): data ports and alarm console found, only common data
    (industrial, political) and a military plan from a container. Retried 2 Nov: 5 more
    downloads, still no classified. Layout and route: `On-Foot.md` §5.3 (Agriculture 1, easy
    alarm, few scans).
  - **Tip from 21 Oct (card 4.11):** one download per landing, then lift off and drop back in —
    the settlement resets with fresh ports. The fastest way to roll many ports, which is what
    classified data needs.
- **✔ Found, 2 Nov 2026 — the raid loop that works:** **Ferenczi-houlden Extraction Exchange**
  (Crucis Sector OY-R b4-4 C 3, unoccupied, democracy; Aisling, Mahon and Kaine present). Dock on
  the settlement's own pad, download, take off, come back: **≈20 min per round trip**
  (Tonton Marcel). 68 downloads in three sessions → **8 classified** (9 units).
- **Odds per download, from the journal** (all data-port downloads since 25 Sept, 115 Power-data
  downloads; malware and ordinary data left out):

  | Type (journal name) | All sites (115) | Ferenczi-houlden, extraction (68) | Other sites (47) | Merits per unit handed in |
  |---|---|---|---|---|
  | Association (`poweremployeedata`) | 29.6 % | 20.6 % | 42.6 % | 540 |
  | Political (`powerpropagandadata`) | 25.2 % | 26.5 % | 23.4 % | 540 |
  | Industrial (`powerfinancialrecords`) | 24.3 % | 23.5 % | 25.5 % | 360 |
  | Research (`powerresearchdata`) | 13.0 % | 17.6 % | 6.4 % | 360 |
  | **Classified** (`powerclassifieddata`) | **7.8 %** | **11.8 %** | **2.1 %** (1, Sarana) | 360 |

  - **≈1 classified in 8 downloads at the extraction site, ≈1 in 47 elsewhere.** Small samples:
    it suggests extraction settlements are better for classified (and research), not proof.
  - **Update, 6–8 Nov — military beats it: Techno Defence Facility** (military, Tucanae Sector
    BV-X b1-1): 52 Power data downloads → association 25.0 %, political 23.1 %, industrial
    21.2 %, **classified 17.3 % (9)**, research 13.5 %. So the "extraction is best" hint above
    doesn't hold: both raided sites beat the scattered early samples. Likelier explanation: the
    early "other sites" were one-port grab-and-run downloads, the raids empty every port.
    `../elite-loot/loot_stats.py --item powerclassified` keeps the running count.
  - About one download in ten gives 2 units instead of 1.
  - **Per-download analysis, 16 Nov 2026** (all journals since 25 Sept; one download = one burst
    of data items from a port, malware left out — so the counts differ a little from the
    table above, which counted items): **217 downloads, 26 with classified (12.0 %)**.

    | Settlement (type, system state) | Downloads | With classified | Rate |
    |---|---|---|---|
    | Ferenczi-houlden Extraction Exchange (extraction, unoccupied) | 82 | 12 | 14.6 % |
    | Techno Defence Facility (military, unoccupied) | 44 | 8 | 18.2 % |
    | **Dias's Territory** (extraction, Sorbago — Torval Exploited) | 53 | 3 | **5.7 %** |
    | Shepherd Command Point (military, ICZ FB-X c1-25 — Torval Exploited) | 3 | 0 | 0 % |
    | Xiao Chemical Enterprise (industrial, unoccupied) | 13 | 0 | 0 % |
    | **Uduike Excavation Complex** (extraction, LPM 26 — Grom Exploited) | 7 | 2 | 29 % |
    | Yan Metallurgic Station (extraction, LHS 480 — Grom Exploited) | 8 | 0 | 0 % |
    | **Schwarz Landing** (military, LPM 26) | 3 | 1 | 33 % |
    | Sharma Analytics (high-tech, Sarana) | 3 | 1 | 33 % |
    | Agricultural, tourist, other industrial sites (≈45 downloads) | 45 | 0 | 0 % |

    By settlement type: **military 18.4 %** (9/49), **extraction 13.4 %** (16/119), high-tech
    1/3; agricultural, tourist and industrial 0 of 46.
  - **Is Dias's Territory bad, or unlucky?** At 2 in 33 (16 Nov afternoon) it could still be luck
    (≈12–22 %). **After three more raids the same day, 3 in 53 (5.7 %)** against **17 %** (23
    in 138) at every other extraction or military site: the chance of doing that badly by luck
    alone is **≈1.6 %**. Most likely **the settlement itself** is poor for classified.
  - **Not Sorbago's state** (16 Nov, extraction + military sites only, per download):

    | Attribute | Dias's Territory | Sites that share it, and their rate |
    |---|---|---|
    | Rival **Exploited**, 4 Powers present, high security | yes | **LPM 26** (Grom Exploited, 4 Powers, high security): 3 in 7 |
    | Empire allegiance, owner = controlling faction, conflict in system | yes | **Techno Defence** (Empire, very high security, election, war): 8 in 44 (18 %) |
    | Wars in the system (2) | yes | Conflicts vs none, all sites: 14.0 % vs 14.6 % — no effect |

    Security (low 14.6 %, high 10.9 %, very high 17.8 %) and Powerplay state (unoccupied 15.9 %,
    exploited 10.9 %) move only because Dias's Territory weighs on the "high" and "exploited"
    rows. No system attribute singles Dias's out; its **layout and ports** (which buildings the
    7 ports sit in) are the likely cause. The journal doesn't say which port a download came
    from, so this can't be tested further from the logs.
  - What the data does say: **extraction and military sites give classified; agricultural,
    tourist and industrial sites haven't, in 46 downloads** (Xiao Chemical: 0 in 13).
  - **Which port? (17 Nov)** The journal can't place a download: `BackpackChange` carries no
    position, building or port name, and on-foot moves aren't logged. Two indirect tests:
    - **Order within the raid** (same route each time → the Nth download is the same port).
      **Ferenczi-houlden**, mapped to buildings with the documented route (`On-Foot.md` §5.1,
      confirmed by Tonton Marcel 17 Nov — valid for uninterrupted runs only):

      | Download # | Building (route) | Classified |
      |---|---|---|
      | 1–2 | CMD (switch room, upstairs) | **6 / 21 (29 %)** |
      | 3, 5 | HAB ×2 | 2 / 20 (10 %) |
      | 4 | EXT, upstairs | **4 / 10 (40 %)** |
      | 6–9 | STO ×2, PWR (last) | **0 / 31** |

      At the site's 14.6 % average, 0 in 31 happens **≈0.7 %** of the time.
      **Every extraction and military site:** downloads #1–4 of a landing **25 / 135 (18.5 %)**,
      #5 onward **1 / 67 (1.5 %)**. Without Ferenczi-houlden: 14 / 94 vs 0 / 26 (≈4 % by
      luck). Dias's 3 classified: downloads #1, #3, #3 of 7.
    - **Two explanations fit, and the routes can't tell them apart:**
      - **The building:** CMD and EXT ports carry classified data, HAB rarely, STO and PWR
        never — and STO/PWR always came last.
      - **The landing:** only the first few downloads after landing can give classified data
        (some per-visit cap or falling odds), whatever the port.
    - **✔ Tested 18 Nov — the building it is** (Tonton Marcel's notes, building by building).
      Same layout as Ferenczi-houlden found elsewhere: **Auclair Metallurgic Base** (Angi A 3 a,
      Torval Exploited). One full run (CMD, HAB, EXT, HAB, STO, STO, PWR): classified once, in
      **CMD**. Three short runs (CMD, HAB, EXT, HAB): classified **only in CMD and EXT** — the
      HABs gave none even as the 2nd or 4th/5th download, so it is not just "early in the
      landing". Per building, all four runs: **CMD 2 / 4, EXT 2 / 6** (the EXT download split
      in two when the technician patrols — both halves are downloads), HAB 0 / 8, STO + PWR
      0 / 3. Small numbers, same trend as Ferenczi-houlden's 31 STO/PWR downloads without
      one.
    - **Rule for the extraction layout ("Extraction 2 – small (+)", `On-Foot.md` §5.1):**
      classified data comes from the **CMD** and **EXT** ports. Short run **CMD → (HAB) → EXT →
      (HAB)**, lift off, land again; STO and PWR only if the common data is wanted. The three
      short runs gave **3 classified in 14 downloads in 36 min** (≈5 an hour) — Dias's
      Territory managed ≈1 an hour.
    - **Why Dias's Territory failed:** it's a **different layout** (7 ports). Its ports likely sit
      in buildings that rarely hold classified data. Pick settlements by layout, not by
      settlement type alone.
    - **Ordinary data dropped with it** (it depends on the building): since 8 Nov most
      downloads also give ordinary data. The 7 classified downloads since then came with air
      quality reports (2), purchase records, tax records, reactor output review, conflict
      history, security expenses, exploration journals, topographical surveys — no building
      type stands out; the samples are tiny.
    - Same picture as a random roll per download, with a rate that differs by settlement.
  - **To test ports properly:** log the position of each download. The journal's `Screenshot`
    event records latitude, longitude, altitude and heading — **press F10 at each data port**
    and the journal ties every download to a spot. Or a small logger reading `Status.json`
    (live latitude, longitude, altitude, inside/outside a building) at each download, run
    beside the game. A dozen raids at one settlement would show whether a port matters.
  - **Downloads per hour still matter:** Dias's Territory gives 7 downloads per raid in ≈17–21
    min — but at 6 % that is ≈1.2 classified an hour. A site at the usual 15–17 % needs only
    ≈8–9 downloads per classified: worth even a slower raid. Next candidates, all in rival-held
    systems: **Uduike Excavation Complex** (LPM 26, extraction, 2 in 4), other extraction or
    military settlements in Torval/Grom systems near Sorbago (check on the galaxy map).
  - Classified data pays **no more per unit** than industrial or research (360) — its value is
    the assignment.
- **Stats:** 2 assignments · **+5,600 merits** each · last: **18 Nov 09:16**, undermining variant
  (12 Nov week), handed in at Crossfield Market, **Marki**: 10 from Dias's Territory (3),
  Uduike / Schwarz Landing (LPM 26, 3) and Auclair Metallurgic Base (Angi, 4), over 15–18 Nov.
  ≈100 Power data downloads in all; the hunt paid ≈67,000 merits of common data on top. First:
  29 Oct week, completed **4 Nov 19:01** at Hale
  Gateway (Tripitaka, Stronghold): 12 needed, 13 handed in (5 on 2 Nov 13:18, 8 more on 4 Nov
  with 65 common data units — Rank 28 → 33). Found at Ferenczi-houlden over 2–4 Nov (≈110 data
  items downloaded). First one: **+187 merits**, 29 Sept, **Sarana**
  (Aisling Stronghold, anarchy) — Sharma Analytics Installation (Sarana 6 a, high-tech), handed
  in at Blaha Dock. Side income from the common data: 234 merits per item handed in (27 Sept,
  Gabraceni). **7 common data items still in the ship locker** (29 Sept) — hand them in. One
  was handed in at Wababa on 1 Oct for only 187 merits. Fresh data from an unoccupied system
  paid 540 per item the same day (card 4.11).

### 4.9 Megaship datalink scans

- **Recognise it:** scan the datalink (uplink) of megaships in Aisling systems.
- **Ship:** the Dart (fast, small, recon limpets on board). Journal event: `DataScanned`
  `$Datascan_ShipUplink;`.
- **Run:**
  - [ ] Megaships sit near planets: supercruise to the planet, drop at the megaship signal.
  - [ ] Target the datalink and scan it, then leave.
  - [ ] Chain systems one jump apart (1 Oct: Primi → Lambda-1 Tucanae → Osane → Ehlanda →
        Fire Fade → HIP 7142, via Cubeo as a hub).
  - [ ] Find them on **Inara** — Search nearest, station type *Bulk Cruiser (Scannable
        megaship)*, power *Aisling Duval (Controlled)*, states Exploited/Fortified/Stronghold.
        Spansh lists only dockable megaships. Select the whole results page and paste it into
        `tools/inara_megaships.txt` (Inara blocks scripts; the file is git-ignored).
  - [ ] Plan the chain: `python tools/pp_week.py` (with the week's other assignments) or
        `python tools/waypoint_route.py --stops 8 [--via "<system>"] [--to Cubeo]`. A system
        with several megaships counts several scans (Karsuki Ti ×2 paid twice, 30 Oct); this
        week's uplink scans (`DataScanned`) are subtracted from the journals.
- **Pitfalls:**
  - **Cubeo paid 0 merits** for two scans (1 Oct 13:40 and 13:46). Every other system paid
    468: Karsuki Ti, Lambda-1 Tucanae, Osane, Ehlanda, Fire Fade (Strongholds), Primi and
    HIP 7142 (Fortified). Cause unconfirmed (Cubeo is Aisling's capital). Skip Cubeo.
  - **Inara's sightings go stale** (7 Dec, Nemesis, Kayimali → Eurybia): 12 acquisition systems
    picked on Inara with megaships "seen under 4 days ago". **Only 2 had one**: Mandu (Naphtha-class
    Tanker) and 9 G. Carinae (Alcatraz-class Reformatory). Inara listed megaships in CD-59 1681
    and Bruth, among others; the journal shows none there. The journals of 296 megaships show they
    **move only at the Thursday tick**: none changed system within a week, and about 40 % moved
    from one week to the next (36 of 89). So a real sighting after the tick holds until the next
    one. Inara's date doesn't show that the megaship itself was seen there after the tick, so
    keep only sightings dated after the last Thursday.
  - **Quick check on arrival:** megaships are logged on their own **5–10 s after arrival**, with
    no honk and no FSS (like stations). If the nav panel shows none after 10 s, jump on.
    `python tools/signals.py --watch` marks them `M`, and `--system NAME` lists them for a past
    visit.
- **Acquisition variant (week of 26 Nov):** megaships in unoccupied **acquisition** systems pay
  **900 per scan** (not 468) and +4,400 for 10. Found 30 Nov – 2 Dec: Tacahuti (A 5, A 9),
  Eingasan B 5, Bulkabil (A 2, A 3 c), LTT 518 3, Ferenchia A 1, LTT 8758 1 d, Tawilo 8,
  HR 8268 3 — all in the Dart.
- **Combine it with faction missions:** Prismatic Imperium's "access the megaship uplink" missions
  (`Mission_HackMegaship`, 0.1–1.9M CR each) are the same scan — credits, Navy progress and
  merits at once (17 Oct).
- **Stats:** 6 assignments · +2,400 merits each + **468 per scan** (acquisition: +4,400, 900 per
  scan) · week of 26 Nov: both done — reinforcement 9/9 (28–29 Nov), acquisition 10/10 (30 Nov –
  2 Dec 16:03) · before: 20–22 Nov, 11 scans
  — HR 5632 ×3 (20 Nov), then **Tripitaka ×2, Sitakapa ×3, Ruwachis ×3 in 31 min** (22 Nov
  21:06–21:37, Marco Polo, route from `tools/waypoint_route.py` + an Inara paste), paid 21:37,
  Rank 56. ≈4 min per megaship when several share a system. 30 Oct, 8 paid scans
  in ≈56 min (Primi, Lambda-1 Tucanae, Osane, Karsuki Ti ×2, Fire Fade, HIP 7142, Jaroahy) —
  **Cubeo's megaship skipped by mistake, as it pays nothing** (pitfall above). 17 Oct: 9 scans
  18:58–20:25 alongside six Prismatic Imperium hack missions (Huang Gun, HIP 7869, Boloine, Clido
  Pi, Koyans…; Segnir abandoned). 1 Oct: 8 paid, 11:57–14:27.
  **~6.5 min per megaship** at a steady pace (6 scans 13:48 → 14:27) → **~4,300 merits/h**;
  ~3,100 merits/h over the whole run.

### 4.10 Aisling sealed contracts

- **Recognise it:** collect `aislingmediaresources` ("Aisling's sealed contracts", Tonton
  Marcel's "Aisling bonds") and deliver them to another Aisling system — sometimes one under
  undermining.
- **Ship:** any hull with a small cargo hold (1 Oct: the Dart, 14 t; 13 Oct: Marco Polo, 30 t).
- **Run:**
  - [ ] Collect at the Power contact (1 Oct: 12 at Medupe City, Cubeo; 13 Oct: 30 at Wheelock
        Settlement, Zeaex).
  - [ ] Deliver to the target system's station.
- **Pitfalls:** none met — 6–7 min from collection to delivery. A bigger load pays a bit more on
  top (+180 for 30, +37 for 12).
- **Stats:** 4 runs · +2,000 merits each · last: 28 Nov, 8 contracts from **West Market, Karsuki
  Ti** → **Chadbourne Station, Reddis**, paid 14:57, Dart. 20 Nov, **Medupe City** (10 contracts, 13:17,
  Nemesis) → **Kessel Platform, HIP 3254** (Stronghold, 13:32; first docking denied, no space),
  via Karsuki Ti — likely the week's *"Transport de marchandises énergétiques"*. 13 Oct, Wheelock Settlement, **Zeaex**
  (Stronghold, 00:42) → **Banks Port, Khepri** (Exploited, four Powers present — undermined,
  00:48). 1 Oct: Medupe City → Roelofs Station, Wababa.

### 4.11 Power data on foot (association / political / research)

- **Recognise it:** download the common Power data types (`poweremployeedata` = association,
  `powerpropagandadata` = political, `powerresearchdata` = research) at settlement data ports,
  and hand them in.
- **Ship / suit:** the Dart (lands close to the settlement); on-foot suit.
- **Run:**
  - [ ] Pick settlements in an **unoccupied** system next to Aisling space (1 Oct: Irush;
        21 Oct: Tucanae Sector BV-X b1-1, one jump from Cubeo).
  - [ ] Prefer a settlement **not** owned by an Imperial faction you're building rep with: every
        download seen is a fine with the owner (21 Oct: HIP 1914 Imperial Society, a Navy-rank
        faction).
  - [ ] ~~One item per landing, then leave~~ (**superseded 2 Nov**: switch alarms and
        authorisation scans off first, then empty every data port, §3 "Power data raid").
        Old method: download, run back to the Dart, lift off,
        supercruise, drop straight back in. The settlement resets — fresh data ports, guards
        calm again (21 Oct: 9 items in 9 drops, ~4–6 min each).
  - [ ] Stealth or brute force: see `On-Foot.md` §1 ("Play-tested 21 Oct").
  - [ ] Hand in at an Aisling Stronghold station (1 Oct: Jones Hub, Kapoongzi; 21 Oct: Roelofs
        Station, Wababa — two jumps).
- **Pitfalls:**
  - 1 Oct took 12 landings for 10 items.
  - Two re-logs on the ground (15:47, 16:07) and ~50 min lost before the first item.
  - Value per item depends on where it came from: **540** (association, political) and **360**
    (research) for Irush data. An older association item from the locker paid **187** at
    Wababa.
  - **21 Oct: 7 `onFoot_dataTransfer` fines (500 CR each) + 1 trespass (250 CR)** with HIP 1914
    Imperial Society — every download that an NPC saw, even with the alarm disabled.
  - **⚠ A rival-held system is not "contested" (15 Nov):** the 12 Nov week's version asks for
    association + political data from an **unoccupied or contested** system ("en proie à une
    acquisition"), handed in at an Aisling **Fortified or Stronghold** in range. Data from
    Dias's Territory, **Sorbago (Torval Exploited)**, handed in at Marki (Stronghold) paid
    merits — **435 per unit** for fresh association/political, 290 for industrial/research/
    classified, 207–310 for older locker stock — but left the assignment at **0/8**. Check the
    system's state on the galaxy map (Powerplay view) before raiding.
  - **⚠ Read where the data must come from and where it must be sold** (5 Nov week): the
    assignment named **industrial or research data from Tucanae Sector BV-X b1-1, sold only in
    Wababa**. On 7 Nov everything was sold at Medupe City instead — paid merits (11,520), but
    nothing toward the assignment, restart from zero. Keep the assignment's data in the ship
    locker until you dock in the named system, and sell nothing else there. Data from other
    systems doesn't count either, even of the right type (the old stacks in the locker were
    ignored).
- **Stats:** 4 assignments · +5,600 merits each · last: 16 Nov, **Shui Wei Sector MI-S b4-1**
  (unoccupied) → **Crossfield Market, Marki** (Stronghold, three jumps): association + political
  from **Xiao Chemical Enterprise** (industrial, docked on its pad), collected alongside the
  malware uploads; 18 units handed in at 12:58 — **540** per association/political unit, 360
  per industrial/research. 8 Nov, **Tucanae Sector BV-X b1-1 →
  Roelofs Station, Wababa**, 9 industrial/research needed (18 of 52 downloads at Techno
  Defence were industrial or research, ≈2 per landing): 27 units handed in at 17:32, **+17,300
  with the bonus** — Rank 36–38. 21 Oct, **Techno Defence Facility**
  (Tucanae Sector BV-X b1-1 5, unoccupied) → Roelofs Station, Wababa — 7 association + 2
  political, **540 merits each** (4,860) — 07:05–08:08 and 11:13–11:54, **~6,000 merits/h with
  the assignment, ~2,800/h without**. 1 Oct: +5,600 merits + **5,040 for the items** (5 association, 3 political,
  2 research) · last: 1 Oct, **Irush A 3 a** (Ganguly's Garden, Ma Hydroponics Hub),
  15:09–17:15. ~2,100 merits/h over the whole session (143 min); ~3,300 merits/h if the lost
  50 min are left out.

### 4.12 Power goods stolen on foot (Power containers) → Aisling system

- **Recognise it:** take Power goods from the **Power containers** at a settlement in a
  **rival Power's** system, and hand them in at an Aisling station. Items seen (13 Oct):
  `powerequipment` (personal protective equipment), `powerinventory` (stock register),
  `poweragriculture`, `powermedical`, `powerresearch`, `powerexperiment`.
- **Ship / suit:** the Dart (lands close to the settlement); on-foot suit.
- **Run:**
  - [ ] Pick a settlement in a rival system next to Aisling space (13 Oct: Kremovi,
        Lavigny-Duval Fortified, one jump from Cubeo via Morinmutino).
  - [ ] Land **outside the no-landing zone** (800 CR `dockingMinorTresspass` fine at Verne
        Landing, 02:06), walk in, empty the Power containers.
  - [ ] Hand in at the nearest Aisling station (13 Oct: Reid Gateway, **Oshanla**, Fortified —
        one jump from Kremovi).
- **Pitfalls:**
  - Goods are worth little on their own: ~52 merits per item (7 items → 367, 5 items → 262).
    The assignment payout is what counts.
  - **Pick the settlement layout:** tourist settlements like Kewell's Club are a poor choice,
    since NPCs ask for scans in almost every building (`On-Foot.md` §5.2). Prefer a layout with
    an authorisation switch you can reach, like the extraction site (§5.1).
  - Took **two trips**: the first hand-in (7 items) paid no assignment; the payout came with the
    second (5 more, 12 in all). Check the required quantity before the first landing.
- **Stats:** 2 assignments · +4,800 merits each · last: 25 Oct, **Heath's Quarry** (Shui Wei
  Sector VT-R b4-4 A 2, Lavigny-Duval Exploited) → **Smoot Station, Chona** (Stronghold) — three
  landings, 18 items (equipment, inventory, extraction samples, a military plan…), paid on the
  10th handed in, 22:07–22:59.
  13 Oct: **Savko Nutrition
  Habitat** (Kremovi A 2) → Reid Gateway, Oshanla — 01:58–03:08, ~70 min with the two trips.

### 4.13 Kill rival Power ships in a named system

- **Recognise it:** destroy ships of **another Power** in the system the assignment names. Only
  ships whose target panel shows a rival Power count (journal `ShipTargeted` → `Power`).
  Minor-faction pirates, even Wanted ones, don't count (17 Oct, HIP 3254).
- **Ship:** combat hull (17 Oct: Nemesis).
- **Where the rival ships are:**
  - [ ] **In a system the rival Power holds:** look for **"Power convoy distress signal"**
        (*Signal de détresse de convoi de puissance*). 17 Oct, Shui Wei Sector VT-R b4-5
        (Lavigny-Duval, Exploited): two signals in 15 min, full of Lavigny-Duval Type-9s,
        Cobras, Vipers and Anacondas, all marked "Enemy". A **"Power weapons fire signature"**
        (*Signature de tirs de puissance*) works too (17 Oct evening, 2 kills).
  - [ ] **In an Aisling system:** rival ships only show up if a rival Power is **present**
        there — check the `Powers` list (system panel, or journal `FSDJump`), the same rule as
        the reinforcement holoscreens (card 4.7). **HIP 3254 lists only Aisling** (17 Oct,
        five visits), despite 42,125 undermining. That undermining most likely comes from rival
        commanders playing in Open, who can't be met in Solo. Convoy dispersals, weapons fire,
        trade beacons and Power wreckage signals there held only minor-faction ships.
  - [ ] **Rivals listed is necessary, not sufficient** (13 Nov): Shui Wei Sector MI-S b4-3,
        next to Sorbago and the named system of the 12 Nov week's assignment, lists Aisling, Lavigny-Duval, Grom and Torval, yet 20 min of signals
        gave no Power convoy distress and no Power weapons-fire signal — only a plain weapons-fire
        signal and a convoy dispersal with two Wanted pirates (+69 and +10 merits for the
        bounties) and two empty Power wreckage signatures. Power signals come and go: if none
        shows, leave and come back later rather than grinding the system.
  - [ ] So in an Aisling system with only Aisling listed, the assignment **can't be done in
        Solo**. Probably not a bug in the mission itself: the game picks a system where rivals
        are active, but in Solo only their effect (the undermining) is visible, not their
        ships. Skip it (§2) — or, if a rival Power is listed, look for its ships at the
        signals above.
- **Acquisition systems: fight in Power conflict zones, see card 4.16.** Elsewhere in
  acquisition systems, rival ships are strays at Power emission signals (1 kill in ≈2 h, 7 Dec).
  In the zones the rival ships are *Lawless*: legal kills, no murders and no bounties.
- **Pitfalls:**
  - **Every kill is a murder** for the system's authorities: 5,000 CR bounty per ship plus
    200 CR per assault (The 10th Legion, 17 Oct). You're **Wanted** in that system afterwards:
    expect the police to join in, and don't dock there.
  - Convoys mix armed escorts and Type-9 haulers; the haulers are slow and tanky, kill the
    escorts first.
  - The journal again wrote the +4,800 payout twice (21:02:04 inside a +4,978, 21:02:05 alone);
    the next line's total shows only one was real (same glitch as card 4.12).
- **Reinforcement variant (30 Oct, Gadagombiri):** the rule held — this Aisling system lists
  **five Powers** (Aisling, Lavigny-Duval, Mahon, Winters, Kaine), so rival ships were there: one
  **Power weapons fire signature** and two **Power convoy distress signals**. Most rival ships
  were **Wanted** (Nakato Kaine, Winters, Mahon): **legal kills with bounties**, no murders — the
  opposite of a rival-held system. 89–134 merits per kill, **+3,200** after ≈10 kills
  (20:21–20:51, 30 min). The bounties were paid at Gooch Survey.
- **Stats:** 5 assignments · last: 7 Dec, **Kayimali** (acquisition, high security) — Nemesis,
  one Power conflict zone, 8 Lawless Winters ships in 8 min (172–345 merits each), +4,800 at
  16:40, 13,802 CR of repairs (card 4.16). 2 Dec, **Untup** (acquisition, unoccupied) — Nemesis, nav beacon
  scan, then 11 rival ships in 15 min (172–302 merits each), +4,800 at 12:04, no hull damage.
  20–21 Nov, **HR 5632** (Aisling Fortified, six Powers
  present) — Nemesis in Power emission drops and convoy distress signals: 8 rival ships, all
  wanted (legal kills, bounties 400–800 CR): Torval Eagle, Grom Eagle, Grom Type-9 (convoy), Mahon
  Python on 20 Nov 16:24–16:57; Lavigny-Duval Viper and Anaconda, Torval Anaconda ×2 on 21 Nov
  11:37–11:54 — **+3,200** at 11:54, ≈110–190 per kill. 30 Oct, **Gadagombiri** (reinforcement) — +3,200. 17 Oct, rival
  system: **+4,800 merits on the 10th kill** + ≈230 per kill (178–312) ·
  17 Oct, **Shui Wei Sector VT-R b4-5** (Lavigny-Duval) — 11 kills in two visits: 5 at 16:11–16:17,
  6 at 20:50–21:03 (one weapons-fire signature, two convoy signals). ≈20 min of fighting in all.
  Cost: 11 murders, ≈57,000 CR of bounties with The 10th Legion.

### 4.14 Power malware uploads (injection = acquisition, tracing = undermining)

- **Recognise it:** collect **Power malware** at an Aisling Power contact and upload it at
  settlement terminals in the target system — each upload uses one from the backpack. Which
  malware depends on the target system's state (below).
- **Ship / suit:** the Dart; on-foot suit.
- **Run (25–26 Oct):**
  - [ ] Collect at the Power contact (Bessel Dock, **Munshin**, Stronghold — 10 at a time).
  - [ ] Land at the rival settlement (**Heath's Quarry**, Shui Wei Sector VT-R b4-4 A 2,
        Lavigny-Duval, one jump), find the terminals, upload.
  - [ ] Same re-landing loop as card 4.11 when things heat up; collect more malware at
        Munshin if needed. Steal the Power goods in passing (card 4.12) — they pay too.
- **Pitfalls:**
  - Two `onFoot_dataTransfer` fines and one *failure to submit to police* (The 10th Legion) on
    26 Oct — the uploads are witnessed like downloads (`On-Foot.md` §1).
  - The payout came on the **11th upload** (10:55), over three landings and ≈3.5 h with a
    break.
- **Two kinds of malware — pick the one that matches the system's state** (Tonton Marcel,
  1 Nov, corrected):
  - **Injection malware** (`powerpreparationspyware`, *Malware d'injection de puissance*) — for
    a system Aisling is **acquiring** (unoccupied). Collected at Bessel Dock, Munshin (26 Oct).
  - **Tracing malware** (`powerspyware`, *Malware de traçage de puissance*) — for **undermining**
    a system another Power holds (i.e. that Power's reinforcement). Collected at **Herreshoff
    Prospect, Kherthaje** (Aisling, 10 at a time). Uploaded at **Kewell's Club, Reorte** (Nakato
    Kaine, Exploited — a resort with **8 data ports**, many guards scanning; route and NPCs in
    `On-Foot.md` §5.2): **195 merits per upload**. Injection malware tried there on 31 Oct did nothing.
  - ❓ **Correction pending — the rule above doesn't fit 26 Oct.** Injection malware paid at
    Heath's Quarry, Shui Wei Sector VT-R b4-4, a **Lavigny-Duval Exploited** system on every
    visit (17, 25, 26 Oct; undermining 406 → 700 meanwhile). At Kewell's Club, Reorte (**Nakato
    Kaine Exploited**), the data ports **grey out injection** and accept tracing (1 Nov).
  - **Hypothesis — it's the `Powers` list, as for holoscreens (4.7) and rival ships (4.13):**

    | System | Held by | Powers present | Injection | Tracing |
    |---|---|---|---|---|
    | Shui Wei Sector VT-R b4-4 | Lavigny-Duval, Exploited | Lavigny-Duval, **Aisling** | ✔ accepted | not tried |
    | Reorte | Nakato Kaine, Exploited | Mahon, Kaine — **no Aisling** | ✘ greyed out | ✔ accepted |
    | Tucanae Sector BV-X b1-1 (7 Nov) | Unoccupied | **Aisling** only | ✔ accepted (11 uploads) | not tried |

    → **Injection** where Aisling is already present (a rival system she can contest or
    acquire); **tracing** where she isn't (plain undermining). To confirm:
    | Shui Wei Sector MI-S b4-1 (16 Nov) | Unoccupied | **Aisling**, Patreus, Grom, Torval | ✔ accepted (10 uploads) | not tried |

    - [ ] Try a tracing malware at Shui Wei Sector VT-R b4-4: greyed out = hypothesis holds.
    - [x] Before collecting, check whether the target system's `Powers` list names Aisling —
          done for MI-S b4-1 (16 Nov): Aisling listed, injection worked. Four systems out of
          four fit the rule.
- **Pitfall — a crash loses the upload:** on 6 Nov a crash to desktop came seconds after an
  upload, as the alarm went off. The upload was never recorded and all the malware was back in
  the locker at the next login. With the page file fix (§4, 7 Nov) there has been no crash since.
- **Malware also at Medupe City:** 10 tracing + 2 injection collected there on 6 Nov — no need
  to fly to Munshin or Kherthaje. **And at Crossfield Market, Marki** (10 injection, 15 Nov).
- **Stats:** 4 assignments · **+5,200 merits** each · last: 16 Nov, **Xiao Chemical Enterprise**
  (Shui Wei Sector MI-S b4-1 A 8, unoccupied, industrial) — injection, 250 per upload, five
  landings over 15–16 Nov (≈2.5 h on foot in all), paid on the **10th upload** (12:48). 7 Nov,
  **Techno Defence Facility**
  (Tucanae Sector BV-X b1-1, unoccupied, military) — injection, **250 merits per upload**, 3
  landings, undetected, paid on the **11th upload** (11:37). 2 Nov: tracing at Kewell's Club,
  Reorte (195 per upload). 26 Oct: Munshin → Heath's Quarry, 07:24–10:55.

### 4.15 Exobiology data sold in a reinforcement system

- **Recognise it:** sell a given value of organic data (5 Nov week: **390,000 CR**) at Vista
  Genomics in a system Aisling reinforces.
- **Ship / suit:** an explorer with a **Detailed Surface Scanner** (Marco Polo) and the
  **Artemis** suit (loadout "EXOBIO SANS ARME") with the Genetic Sampler.
- **Run:**
  - [ ] Pick a planet with biological signals — **Spansh** (exobiology search) beats flying
        out to look: around the bubble, up to ≈1,400 ly out, everything is already discovered.
  - [ ] Map it with the DSS: each genus shows as zones on the planet.
  - [ ] Sample one species three times (log + 2 samples), at the minimum distance the sampler
        shows between samples. Bacterium is a thin film on the ground, easy to walk past.
  - [ ] Sell at **Medupe City, Cubeo** (Stronghold, Vista Genomics ✔). Hencke Orbital (Sorbago)
        and Kenig City also have Vista Genomics.
- **Pitfalls:**
  - **Organic data is lost on death, whatever the ship** — sell before any combat (on 9 Nov the
    Frutexa Acus was carried through a CG combat session in the Nemesis, unsold).
  - First-logged bonus (×5) is never shown in advance: the Codex "new entry" is personal only.
    Bodies near the bubble have been sampled by others — the planet card names who.
  - The journal's `WasFootfalled` flag is **not reliable** (said "false" at LTT 5058 1 c, where
    others had sampled).
- **Value scale (9 Nov, no bonus):** Stratum Tectonicas **19,010,800** · Frutexa Acus
  7,774,700 · Tussock Ventusa 3,227,700 · Bacterium Aurasus 1,000,000. One species covers the
  assignment many times over.
- **Stats:** 1 assignment · **+5,600 merits** · 9 Nov 08:40, two Stratum Tectonicas from
  **HIP 12013 B 5 and B 6** sold at Medupe City (38.0M CR) — Rank 39.

### 4.16 Power conflict zones (acquisition systems)

*Where rival Power ships gather in numbers: the place to do the "kill rival Power members in
acquisition systems" assignment (card 4.13), and likely the acquisition bounty row too (card 4.5)
when wanted ships are about. Rule found on 7 Dec 2026 after ≈3 h of empty systems.*

- **The rule:** a Power conflict zone counts for Aisling only in an **acquisition** system
  (journal `PowerplayState` "Unoccupied"; the galaxy map shows crossed swords over a white disc)
  where:
  1. **two or more Powers are past ≈30 % conflict progress**: they're the ones fighting, and
  2. **Aisling is present**, i.e. in the system's Power list. Any progress will do, even 0 %.
- **Evidence:**

  | System | Date | Powers past 30 % | Aisling | Zones | Result |
  |---|---|---|---|---|---|
  | Untup | 2 Dec | Patreus 114 %, Li Yong-Rui 39 % | 21 % | 11 | 11 kills, Li Yong-Rui and Torval ships, +4,800 |
  | Tricor | 7 Dec | Lavigny-Duval 218 %, Winters 58 %, Li Yong-Rui 53 %, Patreus 36 % | **absent** | 11 | Winters kills, **0 merits** |
  | Kayimali | 7 Dec | Winters 245 %, Lavigny-Duval 47 %, Grom 32 % | 0 % | yes | 8 Winters kills in 8 min, +4,800 |
  | 5 systems, Marco Polo | 7 Dec | a single Power each (55–75 %) | absent | none | — |
  | 20 Shui Wei systems | 7 Dec | Lavigny-Duval alone, or nobody | present | none | — |

  In all three systems with zones, one rival was past 100 %, so its takeover was close; the zones
  are probably the last fight before the system flips, and short-lived. Untup left acquisition
  within days. In September, zones were also logged in Scorpii Sector HW-W b1-7, WZ-P a5-1,
  HM-V b2-2 and KC-V b2-7, and on 8 Oct in Col 285 Sector TL-Y b16-3, some with a single Power
  past 30 %. None of those was entered, so whether they counted is unknown.
- **Finding them:** `python tools/signals.py --find [--from SYSTEM] [--radius 60] [--min 0.3]`
  lists acquisition systems near you with Aisling present and two Powers past the threshold,
  from Spansh's `power` list and `power_conflict_progress` (check its "updated" date, as it lags
  the game). On 7 Dec it found Kayimali, 37 ly from Tricor. Nothing within 80 ly of Cubeo matched
  at 25 %: look in other Powers' borderlands, where Aisling has a toehold. Before dropping in,
  check the system map's Power list for Aisling.
- **On arrival:** zones are *Combat* signals, "Zone de conflit entre puissances" in the nav panel.
  They reach the journal on their own **7–50 s after arrival** (Tricor and Kayimali 7 s, Untup and
  others 40–50 s). No honk or FSS needed. Give each system a minute, then leave if none.
  `python tools/signals.py --watch` prints them live, flagged `***`.
  - Don't confuse them with minor-faction war zones ("Zone de conflit", no "entre puissances"):
    those earn combat bonds, not merits (§3).
  - Unidentified signal sources are a different thing: their type (Power emission, convoy,
    weapons fire…) reaches the journal only once each is resolved in the FSS, one every 2–3 s.
- **In the zone:** the rival ships are **Lawless**, so you can kill them anywhere, high security
  included (Kayimali), with no murder and no bounty. 172–345 merits per kill, +4,800 for the
  assignment. Pick targets carefully: the zone is a free-for-all between the rivals, and you're
  everyone's enemy (13,802 CR of repairs at Kayimali, Nemesis).
- **Pitfalls:**
  - **No Aisling, no credit** (Tricor): the kills went into the void, with nothing in the journal
    to show it.
  - Spansh's progress can be a day old. Untup had already left acquisition when the 7 Dec tests
    began.
  - Ship scans in the zone earned no merits at Tricor or at Kayimali. The 14-merit events at Untup
    came from something else.
- **Stats:** 2 assignments · 7 Dec, **Kayimali** (Nemesis): 8 Winters kills 16:32–16:40, +4,800 ·
  2 Dec, **Untup** (Nemesis): 11 kills in 15 min, +4,800.
