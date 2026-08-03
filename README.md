# 🚀 Selenium & Sabre: AI-Powered News Scraper, Summarizer & Automated Testing Framework

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-000000?style=for-the-badge&logo=ollama&logoColor=white)](https://ollama.ai/)
[![Selenium](https://img.shields.io/badge/Selenium-Web_Automation-43B02A?style=for-the-badge&logo=selenium&logoColor=white)](https://www.selenium.dev/)
[![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-4-FFD43B?style=for-the-badge&logo=python&logoColor=black)](https://www.crummy.com/software/BeautifulSoup/)

---

## 📌 Project Overview

**Selenium and Sabre** is an end-to-end full-stack intelligence application that automates web scraping, contextual data extraction, local AI analysis, and real-time automated behavioral testing. 

The system harvests raw content from diverse blog platforms and online news sources using a hybrid extraction strategy (**Selenium** for dynamic/JavaScript-heavy pages and **BeautifulSoup** for lightweight static HTML parsing). The extracted text is processed through a locally hosted **Ollama** LLM instance via a high-performance **FastAPI** backend, delivering concise summaries, key insights, and sentiment analysis directly to an intuitive **HTML/CSS/JavaScript** dashboard.

Furthermore, **Selenium and Sabre** features an advanced **automated unit and integration testing suite** designed to observe, evaluate, and record application state and performance in real time under dynamic variable inputs.

---

## 🔥 Key Features

### 1. 🕷️ Intelligent Dynamic Scraping Engine
* **Hybrid Extraction Pipeline:** Seamlessly switches between static HTTP parsing (`BeautifulSoup4`) for fast ingestion and browser automation (`Selenium WebDriver`) to execute dynamic JavaScript, handle pagination, and bypass lazy loading.
* **Multi-Source Resilience:** Robust parser architecture designed to extract clean content across varied DOM structures, news blogs, and technical publication sites while stripping away ad noise and boilerplate code.

### 2. 🧠 Local AI Summarization & Analysis (Ollama Integration)
* **Privacy-First Intelligence:** Connects directly to a locally hosted **Ollama** instance (e.g., `llama3`, `mistral`, or `phi-3`), keeping data entirely local without reliance on external API keys or cloud services.
* **Contextual Summarization:** Processes long-form articles into structured bullet-point summaries, core takeaways, entity highlights, and topic tags.

### 3. ⚡ Modern FastAPI Web Service
* **RESTful Endpoints:** Provides fast, non-blocking asynchronous APIs for scraping requests, content summaries, health monitoring, and test run logs.
* **Pydantic Validation:** Strict input validation and data serialization ensure predictable request/response behavior.
* **OpenAPI Documentation:** Auto-generated interactive API docs (`/docs` and `/redoc`) for rapid developer testing.

### 4. 🎨 Interactive User Frontend
* **Clean UI (HTML5 / CSS3 / Vanilla JavaScript):** Responsive dashboard that allows users to submit target URL queues, select summary parameters, track scraping status live, and read clean news digests.
* **Real-Time Data Feed:** Modern asynchronous fetch architecture updating the UI dynamically without full page reloads.

### 5. 🧪 It Shows the Possibility Of Automated Behavioral Testing & Real-Time Monitoring
* **Real-Time Input Verification:** Runs automated test vectors across diverse inputs (malformed URLs, slow endpoints, varying payload sizes, edge-case HTML schemas).
* **Behavioral Recording & Logs:** Captures execution timelines, DOM state snapshots, performance metrics, and assertion passes/fails in real time.
* **Reproducible Test Reports:** Generates structured diagnostic output detailing system resilience under varied conditions.

---

## 🏗️ System Architecture

```
                                    +------------------------------+
                                    |     Target Web / Blog Sites  |
                                    +--------------+---------------+
                                                   |
                                            (Dynamic / Static)
                                                   v
+-----------------------+           +------------------------------+
|   User Browser UI     | <=======> |   Scraping Engine            |
| (HTML5/CSS3/JS)       |   REST    | - Selenium (Dynamic JS)      |
+-----------------------+   API     | - BeautifulSoup4 (Static)    |
            ^                       +--------------+---------------+
            |                                      |
            v                                      v
+------------------------------------------------------------------+
|                      FastAPI Backend Controller                  |
|  - API Routing   - Payload Validation   - Test Runner Engine     |
+-------------------+------------------------------+---------------+
                    |                              |
                    v                              v
+-------------------+----------+   +---------------+---------------+
|    Ollama LLM Host           |   | Automated Real-Time Test Suite|
| (Local Summary & Analysis)   |   | (Behavioral Ingestion & Logs) |
+------------------------------+   +-------------------------------+
```

---

## 🛠️ Technology Stack

| Category | Technology / Library | Purpose |
| :--- | :--- | :--- |
| **Backend Framework** | `FastAPI` | Asynchronous Python REST API web server |
| **Scraping & Automation** | `Selenium WebDriver` | Headless browser execution for dynamic client-rendered content |
| **Static HTML Parsing** | `BeautifulSoup4` (`bs4`) | High-speed structural DOM parsing and cleaning |
| **AI / Summarization** | `Ollama` (Local LLM) | Contextual news summarizing, key point extraction, sentiment tags |
| **HTTP Client** | `httpx` / `requests` | Non-blocking API calls & static content requests |
| **Frontend UI** | `HTML5`, `CSS3`, `JavaScript (ES6+)` | Responsive user dashboard and live log renderer |
| **Automated Testing** | `pytest` / `unittest` / Custom Drivers | Real-time test assertion, input variations, output logging |
| **Process Management** | `uvicorn` | ASGI server execution for FastAPI |

---

## 💻 Installation & Setup

### 1. Prerequisites
* **Python 3.10+** installed
* **Google Chrome** & matching **ChromeDriver** (or Firefox/GeckoDriver for Selenium)
* **Ollama** installed locally ([ollama.ai](https://ollama.ai/))

### 2. Clone Repository
```bash
git clone https://github.com/ayoajetunmobi/SeleniumandSabre.git
cd SeleniumandSabre
```

### 3. Setup Virtual Environment & Dependencies
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/macOS:
source venv/bin/activate
# On Windows:
. env\Scripts ctivate

# Install required packages
pip install -r requirements.txt
```

### 4. Pull and Launch Ollama Model
Ensure Ollama service is running in your background, then pull your preferred model:
```bash
ollama run llama3
```

### 5. Launch the FastAPI Application
```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```
Access the application web interface by navigating to `http://127.0.0.1:8000` in your web browser.  
Access OpenAPI interactive docs at `http://127.0.0.1:8000/docs`.

---

## 🧪 Automated Real-Time Behavioral Testing

One of the defining aspects of **Selenium and Sabre** is its dedicated **automated testing infrastructure**. Scraping web content and orchestrating LLM queries involves non-deterministic runtime environments (network latency, layout changes, rate limits, model response delays).

### Testing Methodology
1. **Dynamic Input Matrix:** The test suite inputs varying data sets—ranging from well-formatted tech blogs to complex news feeds, broken HTML fragments, and malformed URLs.
2. **Real-Time Instrumentation:** As tests run, the framework hooks into application lifecycle events to record:
   * **Execution Latency:** Time taken from ingestion to parsing and final LLM payload generation.
   * **DOM Extraction Yield:** Metrics tracking missing elements, unparsed blocks, or fallback triggers (e.g., falling back from BeautifulSoup to Selenium).
   * **LLM Output Quality Metrics:** Validation of structured output schema from Ollama.
3. **Behavior Logging & Real-Time Visualization:** Execution results and assertion statuses are captured immediately and can be inspected via log outputs or rendered directly into the UI dashboard for live feedback.

### Running Tests
To execute the automated test suite with real-time assertions:
```bash
   run the test as a script
```

---

## 📡 API Reference Overview

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `GET /` | `GET` | Renders the HTML/JS Frontend Dashboard |
| `POST /api/scrape` | `POST` | Accepts a target blog URL; executes Selenium/BS4 extraction |
| `POST /api/summarize` | `POST` | Sends scraped content to Ollama for local AI summary generation |
| `GET /api/tests/run` | `GET` | Triggers automated testing suite and streams results |
| `GET /api/health` | `GET` | Health check endpoint monitoring local Ollama status & driver readiness |


---

## 🔗 Repository Information

* **GitHub Repository:** [https://github.com/ayoajetunmobi/SeleniumandSabre.git](https://github.com/ayoajetunmobi/SeleniumandSabre.git)
* **Author:** Ayo Ajetunmobi

---
*Created with Python, FastAPI, Selenium, BeautifulSoup, and Ollama.*
