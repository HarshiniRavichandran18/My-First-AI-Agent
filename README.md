# Local AI Agent

A local LLM-powered AI agent built using **Hugging Face smolagents, Ollama, and Qwen 2.5 3B**. Uses CodeAgent to generate and execute Python code from natural language instructions through a Streamlit interface.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| smolagents | Agent orchestration |
| CodeAgent | Code generation and execution |
| Ollama | Local model runtime |
| Qwen 2.5 3B | Language model |
| LiteLLM | Model integration |
| Streamlit | User interface |

## Project Structure

```text
LocalAIAgent/
├── app.py              # Streamlit interface
├── agent.py            # Agent configuration
├── tools.py            # Custom Python tools
└── requirements.txt    # Dependencies
```

## Setup & Execution

```bash
# Clone repository
git clone <repository-url>
cd LocalAIAgent

# Download local model
ollama pull qwen2.5:3b

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

**Local URL:** `http://localhost:8501`

## Execution Workflow

```text
User Input
    ↓
Streamlit 
    ↓
CodeAgent (smolagents)
    ↓
LiteLLM
    ↓
Ollama + Qwen 2.5 3B
    ↓
Python Code Generation & Execution
    ↓
Agent Response
```

## Key Concepts

- Local LLM inference using Ollama.
- Agent orchestration with smolagents.
- LLM-driven Python code generation and execution.
- Model integration through LiteLLM.
- Interactive AI application development with Streamlit.
