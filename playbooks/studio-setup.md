---
type: personal
---

# Studio Setup — Draft Plan (nothing decided yet)

---

## What We Actually Know (confirmed)

### Power

- 2 wall sockets left side, 2 wall sockets right side
- Belkin 8-way strip with 2x USB-A ports
- Belkin 8-way strip with 2x USB-C ports
- Basic 4-way strip
- Both Belkin strips currently taped under desk, running to left wall
- Stream Deck powered via USB from PC — no mains plug needed
- Google Home not in active use
- Concern: noise isolation — ideally all audio gear on same circuit. Left wall sockets likely same circuit (not confirmed). Splitting across walls risks ground potential difference and hum.

### Gear — connector facts confirmed

- MOTU Ultralite MK4: 2x combo XLR/TRS mic/instrument inputs (front), 6x TRS line in (rear), 10x TRS line out (rear), 1x TRS headphone jack — 18 in / 22 out total including digital
- FATSO EL7X: 2x XLR in, 2x TRS in, 2x XLR out, 2x TRS out (rear) — plus sidechain insert per channel and external link jacks
- Skulpter 500: can be used as outboard insert, not just an input pre

### Open questions (carried forward)

- Are left wall sockets on a different circuit to right wall sockets? (check fuse box)
- MOTU output assignment — not decided
- FATSO insert routing — not decided
- Skulpter insert routing — not decided (tracking pre vs mix insert vs both)
- Patchbay: not purchased yet
- Pedal routing: TBD

---

## What We Know

### Room
- ~3.5m × 5m
- Desk positioned on the third rule for acoustics
- Island position — space on all sides
- Left side must stay clear (path to ensuite)
- Right side: guitar rack (5-way Hercules), then bass trap, then wall
- Behind desk: weights bench, not much clearance

### Desk
- 160cm wide × 80cm deep
- Dell monitors on a pillar clamp at the back, centred
- KRKs on IsoAcoustics at back left and right corners
- PC under desk to the left
- Macbook centre front — fixed, can't move without breaking stereo image or monitor sightlines

### Current desk surface (left to right)
- Dining placemat (far left)
- MOTU + Captor 8 + Stream Deck + Reamp stacked on top
- Palette 62 modular case
- FATSO + Workhorse + RNDI stacked on top
- BSP + DFAM in front
- Macbook + keyboard
- Notebook + pen (far right)

### Gear inventory (all owned)
- MOTU Ultralite MK4
- Empirical Labs FATSO
- API Workhorse 500-series lunchbox + Elysia Skulpter 500
- KRK Rokit 5 x2
- Moog Palette 62 modular case
- Moog DFAM
- Neve Designs RNDI
- Radial Reamp box
- Two Notes Captor 8
- Komplete Kontrol A61
- Beatstep Pro (BSP)
- Guitar amp (in living room — casual playing, not recording)
- Guitars on 5-way Hercules rack (right of desk)
- Chase Bliss Thermae
- EarthQuaker overdrive
- Stream Deck

### Goals
- Minimise friction between idea and execution
- Easy to start and resume sessions
- No wasted space, every component feeds the end goal
- Better separation between work mode and music mode (same desk, same room)

### What needs to be in arm's reach
- BSP, DFAM, Palette 62 — played/patched directly
- Macbook — calls and work
- Komplete Kontrol A61 — playing keys
- Stream Deck — macro commands
- Notebook + pen

### Set and forget (don't need to be on desk surface)
- MOTU, FATSO, Workhorse/Skulpter, RNDI, Radial Reamp, Captor 8

### Open questions
- Where does the set-and-forget gear go (under desk rack, side rack, other)?
- Patchbay: buy it, where does it live?
- KVM switch: buy it, simplifies Macbook/PC monitor sharing
- How to create a mode switch feeling when the physical setup can't change much
- Ableton template: needs building properly
- Pedal integration: Thermae + EarthQuaker overdrive, no board, routing TBD

---

## Ableton Workflow (nothing decided yet)

### Context
- Ableton Live 10 Suite (upgrade to 12 makes sense before building anything on top)
- Primarily Arrangement View, uses Session View too
- One active project at a time — always the most recent
- Sessions get slow around 30 tracks, mostly sample-based instruments
- No naming, colour coding, or organisation system currently
- Hardware inputs need manual arming each session

### Principles
- AI and automation handle the admin, creative decisions stay with the user
- Goal is zero friction around the creative work, not creative assistance

### Valuable automation (via AbletonOSC / Max for Live + Stream Deck)

**On open / session prep**
- Auto-arm hardware inputs
- Configure external audio effects routing
- Freeze inactive but unfrozen tracks

**During a session**
- One button to freeze all CPU-heavy tracks
- Auto-save on a timer

**Organisation**
- Auto colour code tracks by type
- Auto name tracks consistently
- Group and collapse tracks by type

**On close / export prep**
- Collect and save project assets
- Timestamped backup to separate location

**Browser / presets**
- Tag and surface go-to sounds
- Flag presets used in finished tracks to avoid repetition

**Session state**
- Notes attached to a session — where you were, what needs doing next
- Version snapshots at key points

**Mixing**
- Gain staging checks — flag tracks that are too hot
- Loudness metering against a target

**Arrangement**
- Consistent section markers across projects (intro, drop, outro etc.)
- Template arrangement with placeholder sections

**File hygiene**
- Flag unused samples and clips
- Enforce consistent project folder structure

---

## Power

**Socket 1 (audio side) → Belkin 1:**
- MOTU Ultralite MK4
- Empirical Labs FATSO
- 500-series lunchbox + Elysia Skulpter
- KRK Rokit 5 x2
- Cioks DC7 / Strymon Zuma (pedal PSU)
- USB ports → opportunistic charging (phone/watch at desk)

**Socket 2 (jam station) → small strip:**
- Moog Palette 62 case PSU
- Moog DFAM

**Socket 3 (office side) → Belkin 2:**
- Desktop PC
- Monitor screens x2
- SAD lamp
- Macbook PSU
- USB ports → phone/watch when at desk

**Socket 4 (office side) → direct:**
- Google Home

**Living room extension (optional):**
- Phone charger
- Apple Watch charger

**Not powered at desk:**
- Neve Designs RNDI — passive
- Radial Reamp box — passive
- Patchbay — passive
- Guitar amp — lives in living room

---

## Audio Routing

### MOTU Inputs

| Input | Source | Full chain |
|-------|--------|------------|
| 1 | Vocals / Bass DI / Guitar DI | Mic or instrument → Skulpter 500 DI/pre → MOTU In 1 |
| 2 | Guitar amp capture | Amp speaker out → Captor 8 (load) → RNDI → MOTU In 2 |
| 3 | Modular L | Palette 62 out L → long cable → MOTU In 3 |
| 4 | Modular R | Palette 62 out R → long cable → MOTU In 4 |
| 5 | DFAM | DFAM audio out → long cable → MOTU In 5 |
| 6 | Pedal return (TBC) | Pedal out → MOTU In 6 — routing TBD |
| 7 | FATSO return L | FATSO out L → MOTU In 7 |
| 8 | FATSO return R | FATSO out R → MOTU In 8 |

### MOTU Outputs

| Output | Destination | Full chain |
|--------|-------------|------------|
| 1 | Monitor L | MOTU Out 1 → KRK Rokit 5 L |
| 2 | Monitor R | MOTU Out 2 → KRK Rokit 5 R |
| 3 | Headphones L | MOTU Out 3 → headphones |
| 4 | Headphones R | MOTU Out 4 → headphones |
| 5 | FATSO send L | MOTU Out 5 → FATSO in L |
| 6 | FATSO send R | MOTU Out 6 → FATSO in R |
| 7 | Reamp send (TBC) | MOTU Out 7 → Radial Reamp → pedal in — routing TBD |
| 8 | Spare | — |

### Hardware Insert Loops

**FATSO (mix bus insert):**
```
MOTU Out 5/6 → FATSO in L/R → FATSO out L/R → MOTU In 7/8
```
Always patched. Engaged or bypassed via External Audio Effect on Ableton master.

**Pedal loop (reamp) — TBD:**
```
MOTU Out 7 → Radial Reamp → pedal in → pedal out → MOTU In 6
```
Pedals owned: Chase Bliss Thermae, EarthQuaker overdrive (TBC which one). Interested in expanding for guitar and synth use — both direct and reamped. No pedalboard yet; routing and signal chain not decided.

**Guitar recording chain:**
```
Amp speaker out → Two Notes Captor 8 (reactive load) → RNDI (capture) → MOTU In 2
```
Captor 8 protects the amp. RNDI captures the signal. IR loader in Ableton provides cab simulation.

---

## Patchbay Layout (48-point)

Top row = sources (outputs from gear). Bottom row = destinations (inputs to gear). Arrow = normalled — signal flows through automatically without a patch cable. Break any normal by inserting a patch cable at the front.

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ SECTION 1 — MOTU OUTPUTS                                                    │
│                                                                             │
│  OUT1    OUT2    OUT3    OUT4    OUT5    OUT6    OUT7    OUT8               │
│   ○       ○       ○       ○       ○       ○       ○       ○               │ TOP
│   ↓       ↓       ↓       ↓       ↓       ↓       ↓                       │
│   ○       ○       ○       ○       ○       ○       ○       ○               │ BTM
│  KRK-L  KRK-R   HP-L    HP-R  FTSO-L  FTSO-R  REAMP   SPARE             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ SECTION 2 — SOURCES NORMALLED TO MOTU INPUTS                                │
│                                                                             │
│  SKUL   RNDI   MOD-L   MOD-R   DFAM   PED-R  FTSO-L  FTSO-R              │
│   ○       ○       ○       ○       ○       ○       ○       ○               │ TOP
│   ↓       ↓       ↓       ↓       ↓       ↓       ↓       ↓               │
│   ○       ○       ○       ○       ○       ○       ○       ○               │ BTM
│  IN1     IN2    IN3     IN4     IN5     IN6     IN7     IN8               │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ SECTION 3 — HARDWARE DESTINATIONS                                           │
│                                                                             │
│  OUT5    OUT6    OUT7   REAMP   SPARE   SPARE   SPARE   SPARE              │
│   ○       ○       ○       ○       ○       ○       ○       ○               │ TOP
│   ↓       ↓       ↓       ↓                                                │
│   ○       ○       ○       ○       ○       ○       ○       ○               │ BTM
│ FTSO-L FTSO-R  REAMP   PED-S   SPARE   SPARE   SPARE   SPARE             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ SECTION 4 — EXPANSION (spare)                                               │
│                                                                             │
│   ○       ○       ○       ○       ○       ○       ○       ○               │ TOP
│   ○       ○       ○       ○       ○       ○       ○       ○               │ BTM
└─────────────────────────────────────────────────────────────────────────────┘
```

**Normalled connections (automatic, no patch cable needed):**
- Skulpter out → MOTU In 1
- RNDI out → MOTU In 2
- Modular out L/R → MOTU In 3/4
- DFAM out → MOTU In 5
- Pedal return → MOTU In 6 (TBD)
- FATSO out L/R → MOTU In 7/8
- MOTU Out 5/6 → FATSO in L/R
- MOTU Out 7 → Radial Reamp in (TBD)
- Radial Reamp out → pedal in (TBD)

---

## MIDI & USB Routing

### Desktop PC (USB direct)

| Device | Connection | Purpose |
|--------|------------|---------|
| MOTU Ultralite MK4 | USB | Audio interface + MIDI |
| Komplete Kontrol A61 | USB | MIDI controller — must be PC direct, not hub |
| Ableton Move | USB-C | Sync + file transfer when docked — must be PC direct |
| Samsung SSD | USB | Fast project storage |
| HDD | USB | Archive/backup |
| KVM switch | USB-C | Peripherals + displays |

### Jam Station — CV/Gate & MIDI

| From | To | Type | Purpose |
|------|----|------|---------|
| BSP CV Out 1 | Palette 62 CV in | CV | Pitch sequencing modular |
| BSP Gate Out 1 | Palette 62 Gate in | Gate | Trigger sequencing modular |
| BSP CV Out 2 | DFAM CV in | CV | Pitch sequencing DFAM |
| BSP Gate Out 2 | DFAM Trigger in | Gate | Trigger sequencing DFAM |
| BSP | PC | USB | MIDI to Ableton when recording jams |

### Desk Peripherals — KVM Switch

```
Macbook ──┐
          ├──► USB-C KVM (DisplayPort) ──► Monitor 1
PC ───────┘                          └───► Monitor 2
                                     └───► USB → Mouse
                                     └───► USB → Keyboard
```
One button press switches monitors, mouse, and keyboard between Macbook (work) and PC (music). Buy a DisplayPort-native KVM — not HDMI. Confirm PC has USB-C with DisplayPort output before purchasing.

---

## Jam Station Layout

```
┌─────────────────────┐
│        BSP          │  ← top tier (fixed position — dodgy cable stays undisturbed)
├──────────┬──────────┤
│Palette 62│   DFAM   │  ← lower shelf
└──────────┴──────────┘
```

**CV/Gate patch cables** between BSP, Palette 62, and DFAM stay permanently connected.
**Audio cables** run from Palette 62 and DFAM to MOTU In 3/4/5 — long enough to reach desk without tension.
**Power** from Socket 2 — dedicated to jam station, no shared audio gear.

---

## Ableton Template

### Audio Tracks

| Track | MOTU Input | Devices | Notes |
|-------|-----------|---------|-------|
| Vocals | In 1 | — | Arm when ready |
| Guitar | In 2 | IR loader (cab sim) | Always armed |
| Bass | In 1 | — | Swap cable from vocals at Skulpter DI |
| Modular | In 3/4 | — | Stereo, always live |
| DFAM | In 5 | — | Always live |

### MIDI Tracks

| Track | Device | Notes |
|-------|--------|-------|
| Keys | Komplete Kontrol A61 | Default instrument rack loaded |
| Move | Ableton Move | Clips sync when docked |

### Return Tracks

| Return | Device | Routing | Notes |
|--------|--------|---------|-------|
| A — Pedals | External Audio Effect | Out 7 → In 6 | Any channel can send here |
| B — Reverb | Hybrid Reverb | — | — |
| C — Delay | Echo | — | — |

### Master

| Device | Default state | Notes |
|--------|--------------|-------|
| External Audio Effect (FATSO) | On | Out 5/6 → In 7/8 |
| Spectrum analyzer | Always on | Visual reference |
| Limiter | Bypassed | Safety net only |

---

## Shopping List

| Item | Purpose | Approx cost |
|------|---------|-------------|
| Cioks DC7 or Strymon Zuma | Isolated pedal power if pedal setup grows | £150–200 |
| Neutrik NYS-SPP-L 48-point patchbay | Permanent patch, clean cable management | £60–80 |
| Two-tier keyboard stand | Jam station — BSP on top, Palette 62 + DFAM on shelf | £40–60 |
| Ableton Move | Sketching away from desk | £350 |
| DisplayPort KVM switch (2-port, USB-C) | One-button swap between Macbook and PC | £60–80 |
