# 🔎 Multi-Agent Research System

A smart AI-powered research assistant that turns any research topic into a detailed report. Simply enter a topic, and the system automatically searches the web for relevant information, reads and extracts useful content from different websites, and combines the findings into a structured research report. Finally, an AI critic reviews the generated report to improve its quality.

The project uses LangChain and Google Gemini to search the web, extract useful information, generate research reports, and review the final output.

## 🚀 Features

- 🔍 Web search using Tavily API
- 🤖 Multiple specialized AI agents
- 🌐 Web scraping using BeautifulSoup
- ✍️ Automated research report generation
- 📝 AI-powered report review
- 💻 Interactive Streamlit web application

## 📁 Project Structure

```text
Multi-Agent-Research-System/
│
├── agents.py          # AI agent definitions
├── pipeline.py        # Multi-agent research workflow
├── tools.py           # Web search and scraping tools
├── UI.py              # Streamlit web application
├── requirement.txt    # Required Python packages
└── README.md          # Project documentation
```
