# 03 STORY BLUEPRINT — Pinoy Story + Real-World Math Formula

Inspired by *Filipinoy Story* (*"Paano Kumikita ang Jeepney Driver sa ₱14 na Pamasahe?"* — 11:15, 856K views). Ang secret sauce: **hindi dry infographic, hindi rin puro drama lang** — kundi **heartfelt Pinoy family drama + real-world peso math + mystery clues + emotional twist**.

## 1. Three Supported Modes
| Mode | Target Runtime | Word Count (@ ~2.45 w/s Tagalog) | Best For |
|---|---|---|---|
| `story` (Flagship) | **10:00–12:30** (aim **11:15**) | **1,470–1,950 words** (aim ~1,650) | Deep-dive livelihood / Pinoy economy / family story + twist |
| `explainer` | **3:00–5:30** (aim **4:15**) | **440–830 words** (aim ~625) | Origin story / Pinoy food / history / "Bakit nga ba?" |
| `short` | **1:00–2:00** (aim **1:30**) | **145–300 words** (aim ~220) | Teaser, single-math curiosity hook, or YT Shorts cut |

*(I-measure ulit ang totoong speaking pace sa unang sariling VO mo at i-update ang `TAGALOG_WPS` sa `PIPELINE/scripts/script_check.py`.)*

## 2. The 8-Beat Narrative Arc (`story` Mode — ~11:15)
| Beat | % of Video (~Time) | Layunin | Visual / Overlay Cue |
|---|---|---|---|
| **1. Hook & Impossible Math** | 0–6% (`0:00–0:40`) | Magbukas sa aksyon + concrete na numero/tension (e.g., ₱900 boundary vs ₱14 pamasahe). Walang "Alam niyo ba…" intro. | Establishing hero prop + bold formula number pop |
| **2. Stakes, Bet & 3 Mystery Clues** | 6–13% (`0:40–1:30`) | Isang skeptic (biyenan/kapitbahay) na naghahamon ng **pustahan / konkretong kundisyon**. Magtanim ng **3 tahimik na visual clues** na babayaran sa ending. | Top header formula (`₱200 = HUGAS JEEP`), ECU insert ng clues |
| **3. Starting Deficit & Ledger** | 13–21% (`1:30–2:20`) | Bago pa kumita ng ₱1, magkano na ang utang/gastos (krudo, puhunan, renta)? | **Spiral notebook ledger insert** (`KIKITAIN MUNA`) |
| **4. Grind, Rules & Setbacks** | 21–41% (`2:20–4:35`) | Totoong Pinoy details (discount, barker tip, flat tire, suki, bawal sabit) na nagpapalalim sa deficit. Isang phone call/taunt mula sa skeptic. | Quick cuts (2–4 s), reaction swaps, coin/receipt inserts |
| **5. Math Breakthrough & Hidden Twist** | 41–58% (`4:35–6:30`) | Ang "Aha!" moment sa totoong economics (hal. turnover ng 1 upuan, hulog vs renta). Magdagdag ng hidden ticking clock / panganib. | **Yellow pill callouts** with pin anchor (`₱28`, `1 UPUAN`, `₱100 + ₱100`) + bottom definition bar |
| **6. Moral Climax & Mid-Roll CTA** | 58–76% (`6:30–8:35`) | Sakripisyo: huling biyahe (pera) vs tulong sa pamilya/kapwa. Maglagay ng 1 maikling **mid-roll CTA** sa pinaka-tense na fork in the road (huwag putulin nang matagal). | Shift sa **cool blue night palette**, rain/headlights, close-ups |
| **7. Payoff & Real-World Facts** | 76–86% (`8:35–9:40`) | Bumuhos ang barya sa mesa; eksaktong net profit math. Ikonekta sa **totoong datos/balita/batas** (credited sa `SOURCES.md`). | Coin count ledger + comparison bar / total |
| **8. Emotional Reveal, Callback & Outro** | 86–100% (`9:40–11:15`) | I-reveal ang **3 visual clues** (bakit mahalaga ang bagay na 'yon). Ibalik ang skeptic na may warm humility. Isang tanong para sa comments + 1-line CTA + teaser. | Shift sa **warm golden light** (flashback/morning), callback shot sa clue #1 |

## 3. Required Script Tags (Checked by `script_check.py`)
Ilagay ang planning notes sa **sariling linya sa loob ng `[...]`** pagkatapos ng blank line ng header. **Hindi** ito binabasa sa VO at hindi binibilang na words:
```text
[MODE: story]
[HOOK: ₱900 boundary vs ₱14 pamasahe]
[CLUE: kupas na pangalan sa gilid + gasgas sa manibela + lumang karatula]
[SIGNATURE: kalansing ng barya sa mesa + "Bawal sumabit!"]
[MATH: ₱900 boundary + ₱1,350 diesel = ₱2,250 kailangan bago mag-₱1 net]
[SOURCE: LTFRB/news fare rate, RA 11314/9994/7277, boundary range]
[CTA: mid-roll sa fork-in-the-road + ending comment question]
```

## 4. Script Voice & Dialogue Tips
- **Show, don't lecture:** Sa halip na *"Ang discount ay 20 porsyento,"* ipakita ang estudyanteng nag-abot ng ₱11.20 / ₱12 habang sinasabi ang rule at may yellow callout.
- **Keep dialogue punchy:** 3–8 salita lang kada character line (e.g., *"Wala po, pamilya po kayo."*, *"Ngayong gabi, libre boss."*).
- **Audio/foley cues:** Isulat ang tunog kapag nakakatulong sa pacing (`*clink-clink-clink*`, `*ub-ubo ng makina*`, `*tahol ng aso*`).
- **Pronunciation safety:** Ibaybay nang malinaw sa script ang mga numero kung kailangan sa VO reading, pero panatilihing malinis ang peso symbols (`₱14`, `₱900`, `₱1,350`) para sa captions/overlays.

## 5. `explainer` Mode Skeleton (3–5 min)
1. **Curiosity Hook (0:00–0:20):** *"Bakit nga ba…?"* + startling contrast.
2. **Everyday Context (0:20–1:00):** Ano ang karaniwang akala ng Pinoy?
3. **Origin / Mechanism (1:00–3:00):** 2–3 clear steps na may yellow callouts o notebook math.
4. **Cultural Twist / Real Fact (3:00–4:00):** Isang surprising trivia na supported ng `SOURCES.md`.
5. **Warm Takeaway & Question (4:00–4:30):** Relatable Pinoy ending + comment prompt.

## 6. Pinoy Topic Ideas to Pair With This Blueprint
- *Paano Kumikita ang Sari-Sari Store sa ₱2 na Tubo?*
- *Bakit ₱350 pa rin ang Tubo ng Karinderya / Street Food Vendor?*
- *Paano Nabubuhay ang Tricycle Driver / Grab/Angkas Rider sa Isang Araw?*
- *Saan Napupunta ang ₱1,500 na Bayad Mo sa Tubig / Kuryente?*
- *Bakit May Taga-Tawag (Barker) sa Terminal at Magkano ang Kita Nila?*
*(Laging suriin muna kung may totoong balita/batas/source data bago i-approve ang topic!)*
