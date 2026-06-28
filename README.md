# Multi-Agent Content Generation System

A multi-agent system for generating and publishing content using LangChain.

## Agents

| Agent | Task | Tool |
|-------|------|------|
| Idea Generator | Research and generate 10 ideas | Tavily Search |
| Content Writer | Write full article | Tavily Search |
| Telegram Publisher | Publish to channel | Telegram Bot API + Unsplash |

## Setup

1. Clone the repository:
git clone https://github.com/YOUR_USERNAME/content-agent.git
cd content-agent

2. Install dependencies:
uv sync

3. Set up environment variables:
cp .env.example .env

Then edit .env and add your API keys.

4. Run:
uv run main.py

## Requirements

- Python 3.10+
- OpenAI API Key
- Tavily API Key
- Telegram Bot Token
- Unsplash API Key (optional)