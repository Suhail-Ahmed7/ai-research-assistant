# 🤖 AI Research Assistant

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat&logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/AI-Gemini_2.5_Pro-8E75B2?style=flat&logo=google&logoColor=white)
![LangGraph](https://img.shields.io/badge/Orchestration-LangGraph-FF4B4B?style=flat)
![Status](https://img.shields.io/badge/Status-Active-success)

> **Your autonomous academic research partner.**
> This agent chats with you to identify a topic, scrapes ArXiv for the latest papers, reads them in-depth, and writes a publication-ready paper with mathematical equations.

---

## ✨ Features

| Feature | Description |
| :--- | :--- |
| **🗣️ Topic Discovery** | Interactive chat to brainstorm and refine research directions. |
| **🔎 Smart Search** | Automates queries to the **ArXiv API** to find high-impact papers. |
| **📖 Deep Reading** | Uses **Gemini 2.5-Pro** to analyze full PDF texts and extract key insights. |
| **✍️ Auto-Writing** | Generates structured academic papers (Intro, Methodology, Math, Conclusion). |
| **📄 PDF Publishing** | Compiles valid LaTeX into a professional **PDF** using the Tectonic engine. |

---

## 🛠️ Technical Stack

* **Core Logic:** `Python 3.11+`
* **LLM:** `Google Gemini 2.5-Pro`
* **Agent Framework:** `LangGraph` (State management, Nodes, Edges)
* **Frontend:** `Streamlit`
* **PDF Engine:** `Tectonic` (LaTeX)

---

## ⚡ Quick Start

### 1. Installation
Clone the repo and install dependencies using `uv` (or pip).

```bash
git clone [https://github.com/Suhail-Ahmed7/ai-research-assistant.git](https://github.com/Suhail-Ahmed7/ai-research-assistant.git)
cd ai-research-assistant
uv sync

```

### 2. Configuration

Create a `.env` file in the root directory and add your API key:

```env
GOOGLE_API_KEY=your_google_api_key_here

```

### 3. Usage

Launch the web interface:

```bash
streamlit run frontend.py

```

---

## 📂 Repository Structure

* `ai_researcher_2.py`: **Main Brain** - Defines the agent's workflow and state.
* `frontend.py`: **UI** - The Streamlit chat interface.
* `tools/`:
* `arxiv_tool.py`: Searches ArXiv.
* `read_pdf.py`: Extracts text from PDFs.
* `write_pdf.py`: Renders LaTeX to PDF.



---

## ⚠️ Disclaimer

This tool is for **educational purposes**. Please respect ArXiv's API usage policy and rate limits.

```

```
