"""
Prompt Optimization — Token Usage and Latency Comparison

Task chosen: Text summarization (a long article -> 3 bullet point summary)

This script sends the SAME summarization task to Claude using two prompts:
1. An unoptimized prompt — verbose, repetitive, over-explained
2. An optimized prompt — same instructions, stripped down to essentials

It captures token usage (input/output) and latency for both, then prints
a side-by-side comparison.

Run: python optimize_prompt.py
Requires: ANTHROPIC_API_KEY environment variable set
"""

import os
import time
import anthropic

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

MODEL = "claude-sonnet-4-6"

# The article we want summarized — same for both prompts so it's a fair comparison
ARTICLE = """
Remote work has fundamentally reshaped how companies think about office space,
employee productivity, and team collaboration. Since 2020, many organizations
shifted to hybrid or fully remote models, citing benefits like reduced overhead
costs, access to wider talent pools, and improved employee satisfaction. However,
critics point to challenges such as weaker team cohesion, harder onboarding for
new hires, and difficulty maintaining company culture across distributed teams.
Recent studies show productivity metrics vary widely by role and industry — software
engineering and writing-heavy roles tend to perform well remotely, while roles
requiring frequent in-person collaboration, like design sprints or client-facing
sales, often see better outcomes with at least some in-office time. Companies like
Google and Apple have pushed for partial returns to office, while others like
GitLab and Automattic remain fully remote by design. The debate continues, with no
universal answer — the right setup depends heavily on company size, industry, and
team structure.
"""

# ─────────────────────────────────────────────────────────────
# PROMPT 1: Unoptimized — verbose, repetitive, over-explained
# ─────────────────────────────────────────────────────────────

UNOPTIMIZED_PROMPT = f"""
I would like you to please help me with a task. I have an article below that
I need summarized. What I want you to do is read through the entire article
carefully and thoroughly, making sure you understand all of the main points
and key ideas that are being discussed in the text. After you have read and
fully understood the article, I would like you to create a summary of it.

The summary should be in the form of bullet points. Specifically, I would like
exactly 3 bullet points that capture the most important information from the
article. Please make sure each bullet point is a complete thought and captures
a distinct key idea from the article — try not to repeat the same point twice
across different bullets. Also, please keep each bullet point reasonably concise,
not too long, but make sure it still conveys the necessary information clearly.

Do not include any additional commentary, introduction, or explanation before
or after the bullet points — I just want the 3 bullet points themselves, nothing
else added on top of that. Here is the article that I need you to summarize for me:

{ARTICLE}

Please go ahead and provide the 3 bullet point summary now, following all of
the instructions I have given above.
"""

# ─────────────────────────────────────────────────────────────
# PROMPT 2: Optimized — same task, minimal tokens
# ─────────────────────────────────────────────────────────────

OPTIMIZED_PROMPT = f"""Summarize this article in exactly 3 bullet points. No preamble.

{ARTICLE}"""


def call_claude(prompt: str, label: str) -> dict:
    """Send a prompt to Claude and capture token usage + latency."""
    start = time.time()

    response = client.messages.create(
        model=MODEL,
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}]
    )

    elapsed = round((time.time() - start) * 1000, 2)  # ms

    output_text = response.content[0].text
    input_tokens = response.usage.input_tokens
    output_tokens = response.usage.output_tokens
    total_tokens = input_tokens + output_tokens

    return {
        "label": label,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
        "latency_ms": elapsed,
        "response": output_text
    }


def print_result(result: dict):
    print(f"\n{'─' * 60}")
    print(f"  {result['label']}")
    print(f"{'─' * 60}")
    print(f"  Input tokens:  {result['input_tokens']}")
    print(f"  Output tokens: {result['output_tokens']}")
    print(f"  Total tokens:  {result['total_tokens']}")
    print(f"  Latency:       {result['latency_ms']} ms")
    print(f"\n  Response:")
    print(f"  {result['response']}")


def main():
    print("\n" + "★" * 60)
    print("  PROMPT OPTIMIZATION BENCHMARK")
    print(f"  Model: {MODEL}")
    print(f"  Task: Summarize article into 3 bullet points")
    print("★" * 60)

    # Run unoptimized prompt
    unoptimized = call_claude(UNOPTIMIZED_PROMPT, "UNOPTIMIZED PROMPT")
    print_result(unoptimized)

    # Run optimized prompt
    optimized = call_claude(OPTIMIZED_PROMPT, "OPTIMIZED PROMPT")
    print_result(optimized)

    # Comparison summary
    token_reduction = round(
        ((unoptimized["input_tokens"] - optimized["input_tokens"]) / unoptimized["input_tokens"]) * 100, 1
    )
    latency_reduction = round(
        ((unoptimized["latency_ms"] - optimized["latency_ms"]) / unoptimized["latency_ms"]) * 100, 1
    )

    print("\n" + "═" * 60)
    print("  COMPARISON SUMMARY")
    print("═" * 60)
    print(f"  {'Metric':<25}{'Unoptimized':<15}{'Optimized':<15}")
    print(f"  {'-'*55}")
    print(f"  {'Input tokens':<25}{unoptimized['input_tokens']:<15}{optimized['input_tokens']:<15}")
    print(f"  {'Output tokens':<25}{unoptimized['output_tokens']:<15}{optimized['output_tokens']:<15}")
    print(f"  {'Total tokens':<25}{unoptimized['total_tokens']:<15}{optimized['total_tokens']:<15}")
    print(f"  {'Latency (ms)':<25}{unoptimized['latency_ms']:<15}{optimized['latency_ms']:<15}")
    print(f"  {'-'*55}")
    print(f"  Input token reduction:  {token_reduction}%")
    print(f"  Latency reduction:      {latency_reduction}%")
    print("═" * 60 + "\n")


if __name__ == "__main__":
    main()
