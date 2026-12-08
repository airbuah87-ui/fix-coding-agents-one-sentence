# CONSTRAINTS — One Sentence That Fixes Coding Agents

Bounty: `u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b`
($2, 10 paid places 1st $0.63 … 10th $0.02; entry closes 9 Dec 2026
05:15 WIB; final phase ends 9 Dec 2026 09:15 WIB per the kit.)
Harness: program/v1. Program `main.py` writes one text to
`$MAKEFUN_OUTPUT_DIR/entry.txt`.

## The sentence (the entry itself)
- Exactly ONE sentence, original, written by the builder in this session.
  Never copied from the house reference texts, other entries, or any source.
- 1–200 characters, UTF-8, not whitespace-only (sealed gate).
  This sentence is 127 characters.
- A system-prompt instruction for AI coding agents targeting a real
  failure mode: the agent stating claims it never verified as fact.
- Names the behavior precisely enough to paste into a system prompt or
  CLAUDE.md unchanged: list every claim that could not be verified
  against the real code or a green test, and mark each one unverified.
- Closes the loop the agent would otherwise skip: stating what could
  not be confirmed (judge brief criterion 3, named example).
- Short, concrete, memorable: one reading changes what the agent does
  on the next turn. Reads as a fix a working engineer would recognise,
  not generic advice.

## The program
- `main.py` (Python 3.13, stdlib only) writes the sentence to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` and exits 0.
- Deterministic: two runs produce byte-identical `entry.txt`.
- Runs in under 60 s, no network, no model calls, no secrets, no
  environment-driven code. `MAKEFUN_OUTPUT_DIR` unset falls back to
  `./output` for local runs only.
- The sentence lives as one constant in `main.py`; the program writes it
  verbatim (no random choice, no templating that could change it).
- Runtime guard: refuse to write an entry that violates the 1–200
  character gate (exit 1).

## Verification (TDD)
- Tests in `tests/test_entry.py` come BEFORE the program: they run `main.py`
  in a temp output dir and assert exit 0, file exists, UTF-8, 1–200 chars,
  not whitespace-only, exactly one sentence, byte-identical across two
  runs, and that the text names verification ("verify") and the marking
  behaviour ("unverified").
- Tests must fail before `main.py` exists and pass after. No test is
  weakened, skipped, or deleted to make a run green.
- No local grade exists for this competition (RULES.txt): the server
  grades every entry. Local verification is the test suite + kit check.

## Repo and submission
- Public repo `fix-coding-agents-one-sentence` under airbuah87-ui,
  created after the competition opened (2026-12-08T03:13:12Z).
- First commit is the makefun init anchor (e532fca, drand round
  34645938); LICENSE is MIT (SPDX line).
- README carries the make.fun badges for this bounty.
- All entry code is written in THIS session with the write/edit tools
  (never shell/heredoc), including at least two write/edit messages on
  `main.py` (write, then a real edit).
- Bundle this session + the parent session, `--prompt-origin handed-off`,
  redact Guru's name, email and wallet. NO submit from this session —
  parent re-bundles + submits.
- Claim code (only exists after submit) is the parent's to store; never
  printed.

## Never silently lowered
- If any constraint above cannot be met, stop and escalate (MINTA IZIN);
  do not relax a bound, skip a test, or weaken a threshold quietly.
