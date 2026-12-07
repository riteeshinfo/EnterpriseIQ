# EnterpriseIQ — AI-Powered Company Intelligence Agent

EnterpriseIQ is a Python-based agentic AI application for document-grounded company research, hypothetical financial analysis, and automated business reporting. It combines a Streamlit interface with large language models, retrieval-augmented generation (RAG), and the Model Context Protocol (MCP) to help users explore company documents and turn information into actionable reports.

## Key features

- Upload multiple PDF, DOCX, TXT, CSV, and XLSX documents (up to 20 MB each).
- Ask natural-language questions about company operations, priorities, and business opportunities.
- Retrieve relevant document excerpts with source labels using TF-IDF and cosine similarity.
- Dynamically discover and execute MCP tools through an LLM agent.
- Use OpenAI, local Ollama, or credential-free offline search.
- Calculate hypothetical ROI and net benefit using deterministic Python functions.
- Generate downloadable Word reports and Excel financial models.
- Inspect MCP tool execution traces for debugging and transparency.

## Technology stack

| Component | Technology |
|---|---|
| Programming | Python |
| User interface | Streamlit |
| LLM integration | OpenAI Python SDK, OpenAI models, Ollama |
| Agent orchestration | Asynchronous Python, iterative function calling |
| Tool integration | MCP Python SDK, FastMCP, stdio transport |
| NLP and retrieval | scikit-learn, TF-IDF, cosine similarity |
| Document processing | pypdf, python-docx, openpyxl |
| Reporting | python-docx, openpyxl |
| Testing | Pytest |

## Architecture

```mermaid
flowchart TD
    U[User] --> S[Streamlit dashboard]
    S --> D[Document extraction]
    D --> C[Source-labeled document sections]
    S --> A[Python AI agent]
    A <--> L[OpenAI or Ollama LLM]
    A <--> M[FastMCP server via stdio]
    M --> R[TF-IDF document retrieval]
    C --> R
    M --> F[ROI calculation]
    R --> A
    F --> A
    A --> S
    S --> G[Word and Excel report generation]
```

The agent discovers MCP tool schemas, sends them to the selected LLM, executes requested tools, and returns results to the model. The loop is limited to eight iterations. Offline mode bypasses the LLM and MCP and directly retrieves document excerpts. Reports are generated directly by the Streamlit interface.

### MCP tools

| Tool | Description |
|---|---|
| `search_documents(query)` | Retrieve relevant excerpts and source labels from uploaded documents. |
| `roi(cost, annual_benefit)` | Calculate hypothetical ROI and net benefit. |

## Project structure

```text
EnterpriseIQ/
├── app.py                 # Streamlit interface
├── agent.py               # LLM integration and MCP agent loop
├── mcp_server.py          # FastMCP tool definitions
├── tools.py               # Extraction, retrieval, ROI and reports
├── tests/
│   └── test_tools.py      # Local unit tests
├── requirements.txt      # Python dependencies
├── .gitignore
└── README.md
```

## Installation and setup

Python 3.11 or 3.12 is recommended.

```bash
git clone https://github.com/riteeshinfo/EnterpriseIQ.git
cd EnterpriseIQ
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser. On Windows, activate the environment with `.venv\Scripts\activate` instead.

## AI provider configuration

### Offline search

Select **Offline search (no LLM)** in the sidebar. No API key is needed. This mode retrieves relevant excerpts but does not generate LLM answers or execute MCP calls.

### OpenAI

Select **OpenAI**, enter your API key and a tool-capable model (the default is `gpt-4o-mini`). API charges may apply. You may alternatively set the `OPENAI_API_KEY` environment variable.

### Local Ollama

Install Ollama from https://ollama.com/ and run:

```bash
ollama pull qwen2.5:7b
```

Ensure Ollama is running (use `ollama serve` if needed). Select **Ollama (local)** in the sidebar, set the model to `qwen2.5:7b`, and use `http://localhost:11434/v1` as the endpoint. Local model availability and tool-calling behavior depend on your installation and hardware.

## How to use

1. Expand the sidebar using the double-arrow icon if it is collapsed.
2. Select an AI provider and configure it if necessary.
3. Upload public company documents or enable the fictional sample company.
4. Open the **Research agent** tab, enter a question, and click **Analyze**.
5. Review the response and MCP execution trace (available for LLM modes).
6. Open **ROI & reports**, enter the company name, investment cost and annual benefit, and download the Word or Excel report.

### Example prompts

- Summarize the company's business operations and strategic priorities. Cite the source documents.
- Identify business opportunities and risks supported by the uploaded documents.
- Calculate ROI for an investment of $50,000 with an annual benefit of $85,000.

For a real-document demonstration, use publicly available annual reports. The included fictional sample does not contain real financial results.

### Example financial scenario

| Metric | Illustrative value |
|---|---:|
| Investment cost | $50,000 |
| Annual benefit | $85,000 |
| Net benefit | $35,000 |
| ROI | 70% |

ROI = (annual benefit - investment cost) / investment cost × 100. These are hypothetical inputs, not actual company financial results.

## Testing

```bash
python -m pytest -q
```

The included unit tests cover local document extraction, retrieval, ROI calculations and report generation. Live LLM and MCP integration require separate runtime validation with a configured provider.

## Security and limitations

- Do not commit API keys, credentials or confidential documents.
- Cloud mode sends retrieved excerpts to the selected model provider; use only authorized documents.
- The system prompt instructs the model to treat document contents as untrusted data and avoid unsupported claims; this is not a comprehensive security guarantee.
- Retrieval uses lexical TF-IDF rather than neural embeddings. Scanned PDFs require external OCR.
- The current application does not perform live web research, train predictive ML models, or include automated LLM quality evaluation.
- This is a portfolio prototype, not a validated production deployment. AWS, Slack and PowerPoint integration are not part of this version.

## Future enhancements

- Semantic embeddings and vector retrieval.
- Live company research with source verification.
- Automated LLM evaluation and integration tests.
- Predictive business analytics using validated historical datasets.
- Containerized deployment and observability.

## Author

Riteesh Grandhi — [GitHub](https://github.com/riteeshinfo)

AI-assisted portfolio project. Review, customize, and validate the implementation before representing it as independently developed or production-ready.
