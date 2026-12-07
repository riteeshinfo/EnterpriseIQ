# EnterpriseIQ Streamlit

A portfolio prototype for document-grounded company research and hypothetical ROI analysis. No AWS, Slack or PowerPoint dependencies. Upload PDF, DOCX, TXT, CSV or XLSX files (scanned PDFs need external OCR). TF-IDF retrieval is lexical, not embedding-based. Offline mode searches excerpts without an LLM or MCP. OpenAI and Ollama modes use an actual MCP stdio session and dynamic model tool calls; model must support tool calling. Reports are generated directly in the UI, not by MCP. No live web research or trained prediction model.

## Run (Python 3.11 or 3.12 recommended)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Choose offline search for a credential-free demo. For OpenAI, enter your key in the sidebar (API charges may apply). For local Ollama, install Ollama separately, run `ollama pull qwen2.5:7b` and ensure its server is running. Select Ollama in the sidebar. Upload public company documents or use the explicitly fictional sample. Ask a question, inspect the tool trace, and use ROI & reports to download Word and Excel. Do not upload confidential files to a cloud model without authorization.

## Tests
`python -m pytest -q`

Tests cover local retrieval, extraction, ROI and report generation. Live model/MCP and Streamlit runtime require installed dependencies and separate validation. No production deployment claimed.
