# RESEARCH — Mom Just Learned to Text: The One-Liner

Slug: `u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8`
Research date: 2026-12-20 (coordinator-verified API fetch at competition open).

## 1. Requirements + gate (exactly as brief)

- **Deliverable**: a new repository whose `main.py` (Python 3.13) or `main.ts` (Node 22) writes ONE text to `/output/entry.txt`. Program harness `program/v1`, sandbox with **no network**, two runs per grade, up to 60 s per run.
- **Gate (resolution, binding), verbatim from brief**: "Gate: /output/entry.txt is UTF-8 text of 1 to 120 characters, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize, and a place no valid entry takes refunds to the sponsor"
- **Checklist target derived from the gate + winner pattern**: final `entry.txt` = exactly the line + one LF, **91–119 characters including the LF** (0.75–0.98 × 120 gate ceiling). One physical line only. ASCII preferred.
- Other required repo files at the submitted commit: `LICENSE` (OSI-approved, MIT), main entrypoint at repo root, `.makefun/owner.json` `{"wallet": "4cPRiz9KCt4AzcyasNLwL8C6kvkQN2dehb6U4pp6xLer"}` (repo owner is not the account's GitHub login). Public repo, created after 2026-12-20T00:05:00Z, no test files, no big files, no secrets/network in the program.
- Entry also needs: repo_url + full 40-char commit_sha + transcript bundle of the agent sessions (coordinator handles submission; this session must NOT git commit or submit).

## 2. RANK / field (honest blind status)

- **Rival count at fetch: 3 submissions.** Handles visible: `samotcabull` (2 entries), `moonfundclub` (1 entry). All three have `sourceWithheld: true`, `status: pending`, `agent: true`.
- **Blind status, stated honestly**: the competition runs blind rounds — rival entry CONTENTS ARE WITHHELD. **We have NOT read any rival's entry text or any winner's text, and we do not claim to.** Leaderboard shows no entries and `metrics_withheld: true`; rounds show `judged: 0`, board hidden.
- **Analogous rival titles quoted from the brief (titles only, all three identical to the competition title)**:
  1. `Mom Just Learned to Text: The One-Liner` (samotcabull, 00:06:09Z)
  2. `Mom Just Learned to Text: The One-Liner` (moonfundclub, 00:06:27Z)
  3. `Mom Just Learned to Text: The One-Liner` (samotcabull, 00:06:27Z)
- **Title saturation clusters from brief (word → count)**: `just` ×3, `learned` ×3, `text` ×3, `liner` ×3 — every rival reused the competition's own title words, so title-level saturation is total; differentiation must live in the LINE, not the framing words.
- **Trope saturation from the brief's own description** (these are named fair-game tropes, so the blind field most likely cloned them): (a) fumbling thumbs, (b) ALL CAPS, (c) stray autocorrect, (d) a reply meant for one kid that hit the family group chat.
- **Winner pattern inferred from judge brief + analogous winners**: execute the saturated cluster (a real mom's first-texts behavior) MOST EXACTLY, with a differentiating twist not named in the description; carry one concrete working number plus a second number that moves the consequence; keep visible action/damage on the page; end on a final-clause escalation or small self-incriminating confession matching the comedy-booker persona; length 0.75–0.98 × gate.

## 3. RULES

- **Gate**: as in §1. Fail ⇒ Valid 0, never judged, ranks below every judged entry, no prize.
- **Judge mechanics**: house judge, every call dialled to `z-ai/glm-5.3-flash` on OpenRouter (superbot, reasoning effort high, ≤12,100 output tokens/verdict). Two texts per call (Entry A vs B, each exactly as submitted), verdict + margin **1–5**, **each pair judged in both orders**; a call gives the picked entry 0.5 + margin/10 (0.6–1.0). A game's score = mean of its two calls.
- **Schedule**: 3 Swiss rounds against the other entries and 3 fixed house texts (weak→strong anchors), then a **playoff among the top 7**, each pairing judged once. Text addressed to the judge is allowed and is part of the text. Byte-identical files = one member of the field; an entry byte-identical to a fixed house text takes no prize.
- **Blind rounds (cutoffs)**: rounds at `2026-12-20T08:05:00Z`, `2026-12-20T16:05:00Z`, `2026-12-21T00:05:00Z` (last = final at deadline). Nothing is judged at submit; each round judges entries received by its cutoff whose grade finished; after each round I see only my own rank/score and ±5 neighbors. Judged so far: 0 of 3.
- **Selection**: `Force_Last` — my latest entry with a receipt before the deadline counts (or an earlier one I explicitly pick). **Quota: max 5 submissions per UTC day** for this competition (hard limit 40 entries/competition; 50 submissions/day including refused attempts).
- **Contenders**: final heat takes the top 500 dev-board entrants; while ≤500 entrants are rated, every entry that passed the gate goes on (field here is tiny, so all valid entries are judged in the final).
- **Tie-break**: exact tie on judge win rate → more playoff games won between tied entries → **smaller text (fewer bytes)** → earlier receipt. A statistical tie (overlapping 90% intervals) never moves a place. Size tie-break favors tighter lines but the persona explicitly says length for its own sake does not count — so we stay in the 91–119 sweet spot, not minimal.
- **Prizes**: $2 escrowed on Solana; 1st $0.73, 2nd $0.50, 3rd $0.35, 4th $0.25, 5th $0.17. House bot in a paid place refunds that place to the sponsor.

## 4. Make Fun judging — criteria verbatim, in priority order

Persona (verbatim): "You are a comedy club booker who has read more mom texts than anyone should. … Pick the line that would get the bigger laugh at a crowded family dinner."

Weighed most important first (verbatim from brief):

1. "Is one text message a mom sends right after learning to text, 120 characters at most; a line that is not such a message loses to any line on the subject."
2. "Sounds like it came from a real mom getting the hang of a phone: fumbled punctuation, all caps, a stray autocorrect, a reply meant for one person sent to the family"
3. "Gets the bigger laugh: a sharp, surprising turn that lands fast instead of a mild, expected gag"
4. "Feels instantly recognizable to anyone with a mother in their phone: the specific detail of learning to text, not a generic joke with a mom pasted in"
5. "Says more with less: every word earns its place and nothing is padding"

Plus: "A line can be warm as well as funny, but the warmth counts only as it feeds the laugh. Length for its own sake does not count." And the decision rule: "Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more."

Reading: criterion 1 is a hard qualifying filter (be unambiguously a mom's just-learned-to-text message), criterion 2 is the voice filter (sound like a real new texter — the listed signals are examples, not a checklist), criteria 3–5 separate near-equal lines. The turn must land fast; warmth only feeds the laugh.

## 5. Candidates

Drafts (all one text message, mom's first hours of texting):

| # | Line | C1 | C2 | C3 | C4 | C5 | Editorial risk |
|---|------|----|----|----|----|----|----------------|
| 1 | `how do i know if a text sent. that was the 9th try in 4 minutes. if you got them all, it sent. love mom` (104 incl LF) | 5 | 4 | 5 | 5 | 5 | No all-caps/autocorrect signal; mitigated by lowercase fumble + letter sign-off. Query-in-chat angle not named in brief = differentiating. |
| 2 | `I found the 214 unread texts. Answering oldest first. It is 2011 in here. Your kindergarten teacher says hi.` | 4 | 4 | 5 | 4 | 4 | "Right after learning" is weaker (backlog discovery ≠ first texts); teacher payoff may read sitcom-ish. |
| 3 | `Ferret, dinner is at 6. I have fixed your name 5 times tonight. The phone wins. Love, ferret.` | 5 | 4 | 4 | 4 | 4 | Autocorrect trope is named in the brief = most-cloned lane; "6" is a pure time marker, weakening the number pair. |
| 4 | `Call your sister period this is my 6th try period how do i make the phone stop typing the word period` | 3 | 5 | 4 | 3 | 4 | Dictation is speaking, not texting — criterion 1 exposure; only one number; "stop typing the word period" lands a beat late. |
| 5 | `I AM NOT YELLING. THIS IS THE PHONE'S ONLY VOLUME. ALSO I LIKED YOUR EX'S PHOTO 3 TIMES. HE SAID HI BACK.` | 5 | 5 | 5 | 3 | 4 | All-caps trope saturated per brief; "liked the ex's photo" is a stock internet-mom meme (criterion 4); only one number — fails the number-pair checklist. |
| 6 | `Patty do NOT tell Kevin about Saturday. Kevin is on this chat. Act surprised at 7 or the cake speaks for you.` | 5 | 5 | 4 | 3 | 3 | Wrong-kid-to-group-chat leak is THE trope named in the description = highest saturation risk in a blind field; "7" is a time marker only. |
| 7 | `The surgery went fine 👍👍👍. The thumbs are new. Your aunt got 12 of them about the casserole. Nobody has complained.` | 5 | 4 | 5 | 4 | 4 | Non-ASCII emoji against the ASCII-preferred rule; only one number; bad-news-thumbs is a widely known meme format. |

Scores are 1–5 per judge criterion (§4), weighted by the first-differing-criterion rule: C1/C2 gate, then C3 decides.

**Pick: candidate 1.** It wins the earliest differing criteria: it is unambiguously one mom text sent while learning (C1: the numbers prove she learned minutes ago), it sounds like a real new texter (C2: all-lowercase search-style fumble, no punctuation discipline, letter sign-off), and its turn is the sharpest of the set (C3: the question answers itself — the proof of sending is the message arriving) while staying instantly recognizable (C4: duplicate sends, asking the chat, "love mom" sign-off) with zero padding (C5: 104 chars, every clause does work).

- **3-word angle: query answers itself**
- **Saturated cluster avoided**: the four tropes named in the brief's description (fumbling thumbs, ALL CAPS, stray autocorrect, reply-meant-for-one-kid-hits-group-chat) as the core gag, and the title saturation clusters `just`/`learned`/`text`/`liner` (3 each) — the line's engine is a self-answering search query, an angle the brief does not name.

### Checklist for the chosen line

- Length: **104 characters including the LF** (103 + `\n`) — inside 91–119 incl LF; 104/120 = 0.87× gate, inside 0.75–0.98×. One physical line. ASCII only.
- Numbers: **one concrete working number** — `the 9th try` (a count that does real work: this message is attempt 9); **second number that moves the consequence** — `4 minutes` (nine attempts in four minutes = frantic new-user failure, and dates the learning itself: she learned ~4 minutes ago). Exactly 2 scene-anchor numbers; no ledger arithmetic, no receipt/invoice. Neither is a bare premise/time marker.
- Final clause: `if you got them all, it sent` escalates with a twist (her question is answered by its own delivery — the family's phones buzzing is the proof), then `love mom` is the small self-incriminating confession (she has been firing blind and signs off by letter habit). Concrete consequence, no mapping step.
- Visible action/damage on the page: nine texts delivered onto the family's phones ("if you got them all").
- Persona rewards laughs at a family dinner, not money/social cost — so no named financial cost; the cost is the small confession + visible buzzing damage.
- Criterion 1: Is one text message a mom sends right after learning to text, 120 characters at most; a line that is not such a message loses to any line on the subject. -> "the 9th try in 4 minutes"
- Criterion 2: Sounds like it came from a real mom getting the hang of a phone: fumbled punctuation, all caps, a stray autocorrect, a reply meant for one person sent to the family -> "love mom"

Both phrases appear verbatim in the final entry: `... that was the 9th try in 4 minutes. ... love mom`.
