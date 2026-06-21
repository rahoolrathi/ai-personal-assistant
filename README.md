# 🤝 Personal AI Assistant

A conversational AI assistant built with **Streamlit** and **n8n**, capable of managing your calendar, emails, tasks, notes, and expenses — all from a simple chat interface.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🌐 Web Search | Answer questions on any topic using Google Search |
| 📅 Calendar | Create, view, and manage Google Calendar events |
| 📧 Gmail | Read, summarize, and send emails |
| ✅ Tasks | Create and manage your to-do lists |
| 📝 Notes | Take and retrieve quick notes |
| 💰 Expense Tracking | Log and review your expenses |

---

## 🛠️ Tech Stack

- **Frontend** — Streamlit (Python)
- **Workflow Automation** — n8n (Cloud)
- **AI Agent** — OpenAI GPT (via n8n AI Agent node)
- **Integrations** — Google Calendar, Gmail, Google Tasks, SerpApi

---

## 📁 Project Structure

```
personal-assistant/
│
├── app.py          # Streamlit frontend
├── Personal Assistant WorkFlow.json
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/rahoolrathi/ai-personal-assistant.git
cd personal-assistant
```

### 2. Install dependencies

```bash
pip install streamlit requests
```

### 3. Run the app

```bash
streamlit run app.py
```

### 4. Open in browser

```
http://localhost:8501
```

---

## ⚙️ n8n Workflow Setup

This app sends user messages to an **n8n webhook** which routes them through an AI Agent with multiple tools.

### Webhook URL (Production)
```
https://rahool98.app.n8n.cloud/webhook/32329854-0589-4836-b135-0f593a18b3bd
```

### n8n Tools Connected
- **Google Search** — via SerpApi
- **Calendar Tools** — Create event, Get event, Get all events
- **Gmail Tools** — Get email, Get all emails, Send email
- **Google Tasks Tools** — Create task, Get task, Get many tasks, Delete task
- **Note Tools** — Create note, Get notes, Create note file
- **Expense Tracking** — Calculator, Add expense, Get expenses

### Activating the Workflow
1. Open your n8n workflow
2. Toggle the **Active** switch in the top-right corner
3. Use the **Production URL** — no need to click "Listen for test event"

---

## 🔧 Configuration

In `app.py`, the webhook URL is already set:

```python
response = requests.post(
    "https://rahool98.app.n8n.cloud/webhook/32329854-0589-4836-b135-0f593a18b3bd",
    json={"message": user_message},
    timeout=60
)
```

If you fork this project, replace the URL with your own n8n webhook.

---

## 💬 Usage Examples

| You say | Assistant does |
|---|---|
| `"What's the weather in Karachi?"` | Web search |
| `"Schedule a meeting tomorrow at 3pm"` | Creates Google Calendar event |
| `"Read my latest emails"` | Fetches Gmail inbox |
| `"Add buy groceries to my tasks"` | Creates a Google Task |
| `"Note: call the client on Monday"` | Saves a note |
| `"I spent 500 on food today"` | Logs expense |

---

## 📦 Requirements

```
streamlit
requests
```

Install with:
```bash
pip install streamlit requests
```

---


