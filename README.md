# Iya Basira's Bakery — Shop Assistant (V1)

A beginner-friendly AI agent demo built with [Google's Agent Development Kit (ADK)](https://google.github.io/adk-docs/).

## Quick Start

### 1. Install Google ADK

```bash
pip install google-adk
```

### 2. Add your API key

Copy the example env file and replace `your-key-here` with your Gemini API key (from [Google AI Studio](https://aistudio.google.com/apikey)):

```bash
cp shop_assistant/.env.example shop_assistant/.env
```

Edit `shop_assistant/.env`:

```env
GOOGLE_API_KEY=your-actual-key
```

> Keep `.env` private — never commit your real API key.

### 3. Run the agent

From this folder, launch the ADK web UI:

```bash
adk web
```

Open the URL shown in your terminal, select **`shop_assistant`**, and start chatting (try English or Nigerian Pidgin!).

