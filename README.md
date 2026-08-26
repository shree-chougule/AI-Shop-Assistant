# AI Shop Assistant

This repository contains a small AI shopping assistant built in Python.
It demonstrates:

- a **tool-calling agent** (`agent.py`)
- a simple **chat UI** using Gradio (`app.py`)
- a reusable **website scraper utility** (`scraper.py`)
- extra **LangChain demos** in `/Demo`

---

## 1) Project structure

```text
AI-Shop-Assistant/
├── agent.py                     # Tool-calling assistant logic
├── app.py                       # Gradio chat interface
├── scraper.py                   # URL -> cleaned text utility
├── Demo/
│   ├── summarizer_langchain_demo.py
│   ├── sample_memory_demo.py
│   ├── terminal_memory_chat_demo.py
│   └── ai_engineering_class2_lalli.html
└── README.md
```

---

## 2) How the main app works (end-to-end flow)

### User flow
1. User sends a message in the Gradio UI (`app.py`).
2. `app.py` calls `agent(message)` from `agent.py`.
3. `agent.py` sends the user message and tool definition to the Groq-hosted LLM.
4. If the model decides a tool is needed, it requests `get_price(item)`.
5. Python executes `get_price` using the in-file `PRICES` dictionary.
6. Tool result is sent back to the model.
7. Model returns a final natural-language answer to the user.

### Data flow map
```text
Gradio Chat UI (app.py)
        ↓
agent(user_message) in agent.py
        ↓
LLM call with tool schema
        ↓ (optional tool call)
get_price(item) -> PRICES dict lookup
        ↓
LLM final response
        ↓
Chat UI output
```

---

## 3) File-by-file deep explanation

### `/home/runner/work/AI-Shop-Assistant/AI-Shop-Assistant/agent.py`
- Loads environment variables via `dotenv`.
- Creates OpenAI-compatible client pointing to Groq API.
- Defines `PRICES` as a mini in-memory product store.
- Defines `get_price(item)` tool:
  - normalizes text with `.lower()`
  - safely looks up value with `dict.get(...)`
  - returns formatted price (or `unknown`)
- Declares `tools` schema so the model knows when/how to call `get_price`.
- `agent(user_message)` runs a 2-step reasoning loop:
  1. ask model (with tools)
  2. if tool requested, execute tool and ask model again with tool output
- Returns final text response.

### `/home/runner/work/AI-Shop-Assistant/AI-Shop-Assistant/app.py`
- Imports `agent`.
- Defines `chat(message, history)` callback for Gradio.
- Forwards only the latest `message` to `agent` (current implementation does not use conversation history).
- Launches `gr.ChatInterface` with title/description and `share=True` for a public share link.

### `/home/runner/work/AI-Shop-Assistant/AI-Shop-Assistant/scraper.py`
- Fetches website HTML using `requests`.
- Adds browser-like headers to reduce blocking.
- Auto-prefixes URLs with `https://` if scheme is missing.
- Parses HTML using `BeautifulSoup`.
- Removes noisy tags (`script`, `style`, `nav`, etc.).
- Returns title + cleaned page text.
- Includes a `__main__` test run snippet.

### `/home/runner/work/AI-Shop-Assistant/AI-Shop-Assistant/Demo/*`
- `summarizer_langchain_demo.py`:
  - LangChain prompt + Groq model + output parser chain
  - consumes `fetch_website_contents` from `scraper.py`
- `sample_memory_demo.py`:
  - demonstrates manual history injection into a LangChain prompt
- `terminal_memory_chat_demo.py`:
  - terminal-based chat loop that appends history turn-by-turn

---

## 4) Setup and run

### Prerequisites
- Python 3.10+
- A Groq API key

### Install
```bash
python -m venv venv
source venv/bin/activate            # Windows: venv\Scripts\activate
pip install openai python-dotenv gradio requests beautifulsoup4 \
            langchain-core langchain-groq langchain-openai
```

### Environment variable
Create `.env` in repository root:
```env
GROQ_API_KEY=your_groq_api_key_here
```

### Run main app
```bash
python app.py
```

### Run agent directly
```bash
python agent.py
```

### Run scraper test
```bash
python scraper.py
```

### Run demo scripts
```bash
python Demo/summarizer_langchain_demo.py
python Demo/sample_memory_demo.py
python Demo/terminal_memory_chat_demo.py
```

---

## 5) Important implementation notes

- Price data is currently hardcoded in `PRICES` (not a database).
- Unknown items return `₹unknown`.
- `app.py` ignores Gradio `history`; adding memory would require passing history to the agent.
- Groq uses OpenAI-compatible client syntax with:
  - `base_url="https://api.groq.com/openai/v1"`
  - `api_key=os.getenv("GROQ_API_KEY")`

---

## 6) Troubleshooting

- **`ModuleNotFoundError`**: install missing packages in your active virtual environment.
- **Auth/API errors**: confirm `.env` exists and `GROQ_API_KEY` is valid.
- **No public link from Gradio**: check network/firewall; local URL still works.
- **Website fetch failure**: URL may be blocked, timed out, or invalid.

---

## 7) Suggested next improvements

- Use persistent product storage (database or JSON file).
- Add conversation memory in `app.py` → `agent.py`.
- Add more tools (inventory check, category search, recommendations).
- Add unit tests for `get_price` and scraper behavior.
