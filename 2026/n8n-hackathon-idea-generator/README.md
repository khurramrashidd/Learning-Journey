# 🚀 Hackathon Idea Generator — Telegram Bot (n8n Workflow)

An n8n workflow that acts as a Telegram bot: send it any hackathon problem statement and it instantly replies with 3 structured, AI-generated project ideas powered by Google Gemini.

## Try it here: https://t.me/Hack_idea_gen_bot

## Demo

**Send a problem statement:**

<img width="983" height="367" alt="image" src="https://github.com/user-attachments/assets/da35231e-255c-42de-9771-4521123d0794" />


**Bot replies with 3 ideas:**

<img width="708" height="756" alt="image" src="https://github.com/user-attachments/assets/efd09e6e-350d-4a25-9135-c5f972e5396c" />


---

## What it does

1. You message the Telegram bot with a hackathon problem statement
2. Bot immediately shows a **typing indicator** so you know it's working
3. Bot sends **"⏳ Generating 3 hackathon ideas... Please wait."**
4. Google Gemini generates 3 structured project ideas
5. Bot replies with the full formatted brief including title, approach, tech stack, differentiator, and feasibility score
6. If Gemini fails (rate limit / API issue), bot sends a friendly **error message** instead of silently failing

---

## Workflow Architecture
