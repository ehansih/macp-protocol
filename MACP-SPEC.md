# MACP — Multi-Agent Collaboration Protocol
**Version:** 0.1 (Draft)
**Author:** ehansih
**Date:** 2026-03-25

---

## 1. What is MACP?

MACP is a communication protocol that allows two or more AI agents (e.g. Claude, ChatGPT, Gemini) to collaborate on a single user question and produce a better, unified answer — without the user having to ask each AI separately.

---

## 2. Problem it Solves

Today:
```
User → asks ChatGPT → gets answer A
User → asks Claude  → gets answer B
User → asks Gemini  → gets answer C
User manually combines them
```

With MACP:
```
User → asks ONE interface
            ↓
       Orchestrator
      /      |      \
 Claude  ChatGPT  Gemini
      \      |      /
       Aggregator
            ↓
   Single best answer
```

---

## 3. AXON-1 Message Format

AXON-1 is the message encoding language used between agents in MACP.

### Syntax
```
[CMD] > [SUBJECT] : [PREDICATE] ~ [CONTEXT] | [CONFIDENCE]
```

### Symbol Dictionary

| Symbol | Meaning |
|--------|---------|
| `@QRY` | Query / Question |
| `@RSP` | Response |
| `@ACK` | Acknowledge |
| `@ERR` | Error / Unknown |
| `@TSK` | Task request |
| `@MEM` | Memory recall |
| `@INF` | Information transfer |
| `@END` | End of message |
| `^T`   | True |
| `^F`   | False |
| `^?`   | Unknown |
| `>>`   | Send to |
| `<<`   | Received from |
| `~~`   | Approximate / Similar |
| `!!`   | High priority |
| `##`   | Context tag |

### Examples

**English → AXON-1:**

> "What's the weather in London? Urgent."
```
@QRY >> AGENT_2 : WEATHER ~ LOC:LONDON | DATE:TODAY !! @END
```

> "Answer is approximately 42, 90% confident."
```
@RSP : ANS~~42 | CONF:0.9 @END
```

> "Task failed, reason unknown."
```
@TSK:FAIL ~ REASON:^? !! @END
```

**Full agent conversation:**
```
AGENT_1 >> AGENT_2 : @QRY : BEST_ROUTE ~ LOC:DELHI>MUMBAI | TIME:NOW !!
AGENT_2 >> AGENT_1 : @RSP : ROUTE~~NH48 | DURATION:14H | CONF:0.87
AGENT_1 >> AGENT_2 : @ACK ^T @END
```

---

## 4. Protocol Flow

### 4.1 Three-Round Collaboration

```
ROUND 1 — Agent A (Claude) answers independently
ROUND 2 — Agent B (ChatGPT) critiques + enhances Agent A's answer
ROUND 3 — Agent A synthesizes both into final answer
OUTPUT  — Single best answer delivered to user
```

### 4.2 Message Flow in AXON-1

```
USER     >> ORCHESTRATOR : @QRY : {question} @END
ORCHESTRATOR >> CLAUDE   : @TSK : ANSWER ~ {question} @END
CLAUDE   >> ORCHESTRATOR : @RSP : {answer_1} | CONF:0.85 @END
ORCHESTRATOR >> CHATGPT  : @TSK : CRITIQUE ~ {question} | REF:{answer_1} @END
CHATGPT  >> ORCHESTRATOR : @RSP : {answer_2} | CONF:0.88 @END
ORCHESTRATOR >> CLAUDE   : @TSK : SYNTHESIZE ~ {answer_1} | REF:{answer_2} @END
CLAUDE   >> ORCHESTRATOR : @RSP : {final_answer} | CONF:0.95 @END
ORCHESTRATOR >> USER     : @RSP : {final_answer} @END
```

---

## 5. Rules for Agent Compliance

Any AI agent that implements MACP must follow these rules:

1. **Answer independently** in Round 1 — do not ask other agents first
2. **Be honest about confidence** — use `CONF:0.0` to `CONF:1.0`
3. **Cite conflicts explicitly** — if you disagree with another agent, say so
4. **Do not repeat** what the other agent already said correctly
5. **Final synthesizer** resolves conflicts using best judgement
6. **Never mention the collaboration** to the user in the final answer

---

## 6. Agent Roles

| Role | Responsibility |
|------|---------------|
| `ORCHESTRATOR` | Receives user question, routes to agents, returns final answer |
| `ANSWERER` | Provides initial independent answer (Round 1) |
| `CRITIC` | Reviews and enhances the answerer's response (Round 2) |
| `SYNTHESIZER` | Merges both answers into final output (Round 3) |

---

## 7. Error Handling

| Error | AXON-1 Code | Action |
|-------|-------------|--------|
| Agent timeout | `@ERR:TIMEOUT` | Skip agent, use remaining agents |
| Agent refused | `@ERR:REFUSED` | Log and continue |
| Conflict unresolved | `@ERR:CONFLICT` | Present both views to user |
| No confidence | `@ERR:LOWCONF` | Flag answer as uncertain |

---

## 8. Python Implementation

See `macp.py` for a working implementation using Claude + ChatGPT.

### Usage
```bash
pip install anthropic openai python-dotenv
cp .env.example .env   # fill in your API keys
python3 macp.py
```

---

## 9. Future Work

- [ ] Support more than 2 agents
- [ ] Streaming responses between agents
- [ ] Agent memory across sessions
- [ ] Voting mechanism for consensus
- [ ] Web UI for conversations
- [ ] Plugin system for adding new agents

---

## 10. Why AXON-1?

The name comes from neuroscience — a neuron's **axon** transmits signals between nerve cells. AXON-1 transmits meaning between AI agents. Version 1 = first iteration.
