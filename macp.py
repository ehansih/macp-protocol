#!/usr/bin/env python3
"""
MACP - Multi-Agent Collaboration Protocol
Claude <-> ChatGPT debate to produce the best answer
"""

import os
from dotenv import load_dotenv
import anthropic
from openai import OpenAI

load_dotenv()

CERT = os.path.join(os.path.dirname(__file__), "combined-certs.pem")
os.environ["SSL_CERT_FILE"] = CERT
os.environ["REQUESTS_CA_BUNDLE"] = CERT

import httpx
http_client = httpx.Client(verify=CERT)

claude_client = anthropic.Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    http_client=http_client
)
openai_client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    http_client=http_client
)


def ask_claude(prompt: str) -> str:
    response = claude_client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text


def ask_chatgpt(prompt: str) -> str:
    response = openai_client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1024
    )
    return response.choices[0].message.content


def collaborate(question: str) -> str:
    print("\n" + "="*60)
    print(f"QUESTION: {question}")
    print("="*60)

    # ROUND 1 — Claude answers independently
    print("\n[ROUND 1] Claude is answering...")
    claude_answer = ask_claude(f"Answer this question thoroughly:\n\n{question}")
    print(f"\nClaude:\n{claude_answer}")

    # ROUND 2 — ChatGPT reviews Claude's answer and enhances it
    print("\n" + "-"*60)
    print("[ROUND 2] ChatGPT is reviewing Claude's answer...")
    gpt_prompt = f"""The user asked: "{question}"

Claude (another AI) answered:
{claude_answer}

Your job:
1. Point out anything Claude got wrong or missed
2. Add anything important Claude didn't mention
3. Keep what Claude got right
Give your enhanced version."""

    gpt_answer = ask_chatgpt(gpt_prompt)
    print(f"\nChatGPT:\n{gpt_answer}")

    # ROUND 3 — Claude synthesizes both into the final best answer
    print("\n" + "-"*60)
    print("[ROUND 3] Claude is synthesizing the final answer...")
    final_prompt = f"""The user asked: "{question}"

Your initial answer was:
{claude_answer}

ChatGPT reviewed your answer and said:
{gpt_answer}

Now produce the FINAL best answer by:
1. Keeping what both of you agreed on
2. Resolving any conflicts using your best judgement
3. Incorporating valid points ChatGPT added
4. Making it clear, structured, and complete
Do NOT mention that this was a collaboration — just give the best answer."""

    final_answer = ask_claude(final_prompt)

    print("\n" + "="*60)
    print("FINAL ANSWER (Claude + ChatGPT collaboration):")
    print("="*60)
    print(f"\n{final_answer}\n")

    return final_answer


if __name__ == "__main__":
    print("MACP — Multi-Agent Collaboration Protocol")
    print("Claude + ChatGPT working together for you")
    print("Type 'exit' to quit\n")

    while True:
        question = input("Your question: ").strip()
        if question.lower() in ("exit", "quit"):
            break
        if not question:
            continue
        collaborate(question)
