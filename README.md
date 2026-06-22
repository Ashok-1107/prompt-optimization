# Prompt Optimization — Token Usage and Latency Comparison

A script that compares an unoptimized prompt vs an optimized one for the same task using Claude's API. The idea is simple — verbose prompts cost more tokens and often respond slower, so I wanted to see exactly how much you save by writing tighter prompts.

Task picked: summarizing an article into 3 bullet points. Same article both times, two different prompt styles.

---

## How it works

The script sends two prompts to Claude for the exact same task:

1. **Unoptimized prompt** — long, repetitive instructions, explains the same thing multiple times (~485 input tokens)
2. **Optimized prompt** — same instructions stripped to the essentials (~238 input tokens)

It captures input tokens, output tokens, and latency for both, then prints a side-by-side comparison.

---

## Setup

```bash
pip install -r requirements.txt
```

Set your API key:

**Mac/Linux:**
```bash
export ANTHROPIC_API_KEY=your_key_here
```

**Windows PowerShell:**
```powershell
$env:ANTHROPIC_API_KEY="your_key_here"
```

Run the script:
```bash
python optimize_prompt.py
```

---

## Actual Results

```
────────────────────────────────────────────────────────────
  UNOPTIMIZED PROMPT
────────────────────────────────────────────────────────────
  Input tokens:  485
  Output tokens: 154
  Total tokens:  639
  Latency:       4338.49 ms

────────────────────────────────────────────────────────────
  OPTIMIZED PROMPT
────────────────────────────────────────────────────────────
  Input tokens:  238
  Output tokens: 134
  Total tokens:  372
  Latency:       4004.98 ms

════════════════════════════════════════════════════════════
  COMPARISON SUMMARY
════════════════════════════════════════════════════════════
  Metric                   Unoptimized    Optimized
  -------------------------------------------------------
  Input tokens             485            238
  Output tokens            154            134
  Total tokens             639            372
  Latency (ms)             4338.49        4004.98
  -------------------------------------------------------
  Input token reduction:  50.9%
  Latency reduction:      7.7%
════════════════════════════════════════════════════════════
```

---

## Output quality comparison

Both prompts produced the same 3 bullet points covering the same key ideas:
- Remote work adoption since 2020 and its tradeoffs
- Productivity variation by role type
- No universal answer — depends on company/team context

The optimized prompt got there in **247 fewer input tokens** with no loss in quality.

---

## Why this matters

Input tokens are the easiest thing to cut without losing quality. The unoptimized prompt explains the same constraint 3 different ways — Claude doesn't need the repetition, it just adds tokens and cost.

At scale — say 10,000 requests a day — a 50.9% reduction in input tokens cuts API costs roughly in half. For high-volume production apps, this kind of optimization matters a lot.

---

## What changed between the two prompts

- Removed repeated instructions saying the same thing in different words
- Removed unnecessary politeness ("I would like you to please...")
- Removed restating the task at the end ("Please go ahead and provide...")
- Kept the actual constraint (3 bullets, no preamble) — said once instead of three times

---

*Ashok Sravan Gajjala — June 2026*