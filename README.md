<div align="center">

# 💻 IT Helpdesk AI Assistant (Streamlit + Ollama)

### A private, local AI helpdesk agent that checks laptop details, creates support tickets and tracks ticket status, all in a clean Streamlit chat app.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Chat%20UI-FF4B4B?logo=streamlit&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-000000)
![Gemma](https://img.shields.io/badge/Model-Gemma%204-4285F4?logo=google&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white)
![Local AI](https://img.shields.io/badge/AI-100%25%20Local-2E8B57)

</div>

---

## 📑 Table of Contents

- [✨ Features](#-features)
- [🧭 How It Works](#-how-it-works)
- [🧰 Tech Stack](#-tech-stack)
- [📂 Project Structure](#-project-structure)
- [🧠 The Three AI Tools](#-the-three-ai-tools)
- [🗄️ Database and Sample Data](#️-database-and-sample-data)
- [🚀 Getting Started (Step by Step)](#-getting-started-step-by-step)
- [📱 Open It on Your Phone (Optional)](#-open-it-on-your-phone-optional)
- [💬 Example Conversations](#-example-conversations)
- [⚙️ Configuration](#️-configuration)
- [🧯 Troubleshooting](#-troubleshooting)
- [⚠️ Limitations](#️-limitations)
- [🗺️ Ideas for Improvement](#️-ideas-for-improvement)
- [📄 License](#-license)

---

## ✨ Features

| | Feature | Description |
|---|---|---|
| 💬 | **Natural-language helpdesk** | Employees describe a problem in plain English and the AI decides what to do. |
| 💻 | **Laptop lookup** | Get the brand, model, serial number and status of an employee's laptop. |
| 🎫 | **Ticket creation** | Create an IT support ticket with a description and a priority (Low, Medium or High). |
| 🔎 | **Ticket tracking** | Check the status of any ticket by its number. |
| 🔒 | **100% local AI** | Runs on Ollama on your own computer. No cloud AI service and no API key. |
| 🛡️ | **Guarded answers** | The AI must use tools for database facts and must never invent employee data, ticket IDs or statuses. |
| 🗄️ | **Auto database setup** | The database and sample employees are created automatically when the app starts. |
| 🧹 | **Clear button** | Reset the conversation from the sidebar. |
| 🚨 | **Friendly errors** | If Ollama isn't running, the chat shows a clear error instead of crashing. |

---

## 🧭 How It Works

```mermaid
flowchart LR
    U["👤 Employee"] --> S["app.py<br/>Streamlit chat UI"]
    S --> A["ai_agent.py<br/>chat_with_agent()"]
    A <--> O["🦙 Ollama<br/>gemma4:latest"]
    A --> T["helpdesk_tools.py<br/>3 tools"]
    T <--> D[("SQLite<br/>helpdesk.db")]
    S -. "on startup" .-> I["database.py<br/>create tables + sample data"]
```

1. When the app starts, `database.py` creates the tables and sample employees (once per server start).
2. You type a message in the chat box.
3. The agent sends the conversation, the system rules and the three tool definitions to the model in Ollama.
4. If the model needs data, it asks for a tool. Python runs that tool against the SQLite database and returns the result.
5. The model explains the result in friendly language. This loop repeats up to **5 times** per message.

---

## 🧰 Tech Stack

| Tool | Used for |
|---|---|
| **Python** | Application logic |
| **Streamlit** | Chat interface |
| **Ollama** + **Gemma 4** | Local large language model with tool calling |
| **ollama** (Python package) | Talking to the Ollama server |
| **SQLite** | Storing employees and tickets |

---

## 📂 Project Structure

```text
ollama-helpdesk-streamlit/
├── app.py               # 🖥️ Streamlit chat interface (entry point)
├── ai_agent.py          # 🤖 System prompt, tool definitions and the tool-calling loop
├── helpdesk_tools.py    # 🛠️ The 3 tools that read and write the database
├── database.py          # 🗄️ Tables and sample employees
├── config.py            # ⚙️ Model name, Ollama address, database path
├── requirements.txt     # 📋 Dependencies
├── .gitignore           # 🚫 Keeps the database and private files out of GitHub
└── README.md
```

> ⚠️ **File names matter.** The files import each other by name, so they must be called exactly `config.py`, `database.py`, `helpdesk_tools.py` and `ai_agent.py`. If your copies have suffixes like `_1`, remove them. Name the Streamlit file `app.py` to match the run command below.

`helpdesk.db` is created automatically the first time the app runs.

---

## 🧠 The Three AI Tools

| Tool | Inputs | What it does |
|---|---|---|
| `check_laptop_details` | `employee_id` | Returns the employee's name, department, laptop brand, model, serial number and status. |
| `create_support_ticket` | `employee_id`, `issue_description`, `priority` | Saves a new ticket as **Open** and returns its ticket number. |
| `check_ticket_status` | `ticket_id` | Returns the ticket's details, priority, status and creation time. |

### Rules the AI follows

- Ask for the employee ID if it is missing.
- Never invent employee information, ticket IDs or statuses.
- Collect an employee ID and a clear issue description before creating a ticket.
- Use **Medium** priority when you don't say otherwise.
- Explain any error from a tool clearly.

---

## 🗄️ Database and Sample Data

### Tables

| Table | Columns |
|---|---|
| `employees` | `employee_id` (primary key), `employee_name`, `department`, `laptop_brand`, `laptop_model`, `serial_number`, `laptop_status` |
| `support_tickets` | `ticket_id` (auto number), `employee_id` (linked to employees), `issue_description`, `priority`, `status` (default Open), `created_at` |

### Sample employees

| Employee ID | Name | Department | Laptop | Status |
|---|---|---|---|---|
| `EMP101` | Rahul Sharma | IT | Dell Latitude 5420 | Active |
| `EMP102` | Priya Das | Finance | HP EliteBook 840 | Active |
| `EMP103` | Amit Roy | HR | Lenovo ThinkPad E14 | Under Maintenance |

The sample IDs are also shown in the app's sidebar.

---

## 🚀 Getting Started (Step by Step)

### ✅ Prerequisites

- **Python 3.10 or newer**
- **pip**
- **Ollama**, a recent version, from [ollama.com/download](https://ollama.com/download). Gemma 4 needs a recent Ollama release, so update if you installed it a while ago.
- Enough memory for the model. The default `gemma4:latest` is roughly a **10 GB download** and works best with a GPU or a computer with about 16 GB of memory. Smaller options are listed under [Configuration](#️-configuration).

---

### Step 1 · Get the project

```bash
git clone <your-repository-url>
cd ollama-helpdesk-streamlit
```

Or download the ZIP and extract it.

---

### Step 2 · Create a virtual environment

**Windows (PowerShell)**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

✅ You should see `(.venv)` at the start of your prompt.

---

### Step 3 · Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

### Step 4 · Download the AI model 🦙

Make sure Ollama is installed and running, then pull the model this project uses:

```bash
ollama pull gemma4:latest
```

Check that it's available:

```bash
ollama list
```

---

### Step 5 · Launch the app 🚀

```bash
streamlit run app.py
```

Open the URL Streamlit prints (usually **http://localhost:8501**).

> The database and sample employees are created **automatically** on startup. You don't need a separate setup command. (You *can* run `python database.py` manually if you want to create it in advance.)
>
> If `streamlit` isn't found, use `python -m streamlit run app.py`.

---

### Step 6 · Try it out 🧪

1. Type: *"What laptop does EMP101 have?"*
2. Type: *"My screen is flickering. I'm EMP102."*
3. Note the ticket number the AI gives you, then ask: *"What's the status of ticket 1?"*

---

## 📱 Open It on Your Phone (Optional)

Streamlit apps work in any browser, so your phone can use the app while it runs on your computer.

1. Connect your phone and computer to the **same Wi-Fi**.
2. Start the app so it accepts connections from other devices:

   ```bash
   streamlit run app.py --server.address 0.0.0.0
   ```

3. Streamlit prints a **Network URL** such as `http://192.168.x.x:8501`.
4. Type that address into your phone's browser.

> 🔒 **Be careful on shared networks.** The app has no login, so anyone who can reach that address can use it. Use it only on a network you trust. The AI and database still run on your computer, so keep it on and keep Ollama running.

---

## 💬 Example Conversations

| You say | What happens |
|---|---|
| *"What laptop does EMP101 have?"* | Runs `check_laptop_details` and shows the Dell Latitude 5420 details. |
| *"Check my laptop."* | The AI asks for your employee ID first. |
| *"My laptop screen is flickering. I'm EMP102."* | Creates a Medium priority ticket and tells you the ticket number. |
| *"This is urgent, EMP103's laptop won't start. High priority please."* | Creates a High priority ticket. |
| *"What's the status of ticket 1?"* | Runs `check_ticket_status` and reports the details. |
| *"Check ticket 999."* | Reports clearly that no such ticket exists. |

---

## ⚙️ Configuration

All settings are in `config.py`:

| Setting | Default | Meaning |
|---|---|---|
| `OLLAMA_MODEL` | `gemma4:latest` | The model used. Pull it first with `ollama pull`. It must support tool calling. |
| `OLLAMA_HOST` | `http://localhost:11434` | Where Ollama runs. Can be overridden with the `OLLAMA_HOST` environment variable. |
| `DATABASE_PATH` | `helpdesk.db` in the project folder | Where the SQLite file is stored. |
| `MAX_HISTORY_MESSAGES` | `20` | How many recent messages the AI remembers. |

### Choosing a model size

Gemma 4 comes in several sizes. If `gemma4:latest` is too heavy for your computer, try a smaller one and set `OLLAMA_MODEL` to match:

| Tag | Best for |
|---|---|
| `gemma4:e2b` | Laptops and low-memory computers |
| `gemma4:e4b` | Most users (this is the default `latest`) |
| `gemma4:26b` | Higher quality, needs much more memory |

> The sidebar and the page caption read the model name from `config.py`, so the sidebar updates automatically. The caption "Powered by Ollama and Llama 3.1" in `app.py` is plain text, so edit it if you change models.

### Adding more employees

Add rows to the `sample_employees` list in `database.py` and restart the app. Existing employees are kept, and new ones are added.

---

## 🧯 Troubleshooting

| Problem | Fix |
|---|---|
| "Unable to connect to the AI service" | Start Ollama (open the Ollama app or run `ollama serve`) and try again. |
| `model "gemma4:latest" not found` | Run `ollama pull gemma4:latest`. |
| Model won't load or the error mentions an unsupported or unknown model | Update Ollama to the latest version, then pull the model again. |
| Out of memory or very slow replies | Switch to a smaller model such as `gemma4:e2b` in `config.py`. |
| `ModuleNotFoundError` | Activate your virtual environment and run `pip install -r requirements.txt`. |
| `ModuleNotFoundError: No module named 'config'` (or `database`, `ai_agent`, `helpdesk_tools`) | A file still has a suffix like `_1` in its name. Rename it to the exact name shown in Project Structure. |
| Phone can't reach the app | Check both devices are on the same Wi-Fi, you started Streamlit with `--server.address 0.0.0.0`, and your firewall allows Python on private networks. |
| `streamlit` not recognised | Use `python -m streamlit run app.py`. |
| Wrong tool used or rule ignored | Small local models can slip. Rephrase the request or try a larger model. |
| Want a fresh database | Stop the app, delete `helpdesk.db`, and start the app again. |

---

## ⚠️ Limitations

- 🔓 **No login.** Anyone who can open the app can look up any employee's laptop by ID and create tickets. This is a demo, not a secure production system.
- 👥 **Shared database.** Every browser session uses the same `helpdesk.db`, so all users see the same tickets.
- 🧠 **Chat history lasts only for the browser session.** It clears when you refresh the page. Tickets and employees are saved permanently.
- 🎫 **Tickets can't be updated or closed** from the app. New tickets stay "Open", and there is no tool to list all tickets.
- ⏳ **The page waits for the reply.** The model's whole answer appears at once, not word by word, and the input is busy until it finishes.
- 🚨 **Every failure shows as a connection error.** The message always suggests checking Ollama, even when the real problem is something else such as a missing model. Read the error line underneath.
- 🤖 **Small local models can make mistakes.** Always verify important information.
- 🎓 Sample data only: three employees.

---

## 🗺️ Ideas for Improvement

- [ ] Add employee login or PIN verification before showing laptop details
- [ ] Add tools to list a user's tickets, update status and close tickets
- [ ] Stream the AI's reply word by word with `st.write_stream`
- [ ] Let users choose the model from the sidebar
- [ ] Add more IT tools (password reset guidance, software requests, asset inventory)
- [ ] Add a knowledge base for common fixes
- [ ] Add an admin page for IT staff to see and manage all tickets
- [ ] Add automated tests for the three tools
- [ ] Deploy inside a company network with authentication

---

## 📄 License

No license is currently specified. Add a `LICENSE` file (for example MIT) before sharing or redistributing the project.

---

<div align="center">

**Built with Streamlit 🎈 · Powered by Ollama 🦙 · Your data stays on your machine 🔒**

⭐ If this project helped you, consider giving it a star!

</div>
