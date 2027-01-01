# Enterprise RAG Assistant

A Streamlit assistant for asking questions about a PDF using LangChain, FAISS and DeepSeek.

## Setup

Use Python 3.12 in a virtual environment.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The app splits a brief into overlapping 1,000-character passages, indexes embeddings in FAISS and sends the three most relevant passages with each question to the chat model. The prompt asks the assistant to abstain when the source lacks an answer.

## Try it

```bash
python smoke_test.py
python generate_pdf.py
```

The first command tests the PDF, vector search and chain with local stand-ins for both model calls. The second creates a sample Project Nova brief. For interactive use, set `OPENROUTER_API_KEY` in a local `.env` file and run `streamlit run app.py`. Ask “What database is used?” and compare it with “What is on the lunch menu?” Check model availability and pricing first. Embedding and chat requests send document text to external providers. Use the sample or authorised documents only.

## Files

- `app.py` contains the Streamlit chat interface.
- `rag_engine.py` handles splitting, embedding, FAISS retrieval and generation.
- `generate_pdf.py` builds the example brief locally.
- `evaluate.py` checks expected terms and abstentions, then writes a local CSV. This uses live API calls.
- `calculate_latency.py` summarises response times after evaluation.

The offline check passed with a fictional one-page brief. It tests the pipeline plumbing. Live answer quality and provider latency require a configured account.

Adapted from [the original project collection](https://github.com/Adi8642/projects/tree/06a0c97c9eb88638691d6ea4ec9885202eb3422d).

## More projects

[TenderPilot DE](https://github.com/avsaditya9686/Tenderpilot) · [StockPulse](https://github.com/avsaditya9686/StockPulse) · [LLM Chatbot with Session Memory](https://github.com/avsaditya9686/n8n-LLM-Chatbot) · [Telecom Customer Churn Prediction](https://github.com/avsaditya9686/Customer-Churn-Prediction) · [Earthquake and Tsunami Analysis](https://github.com/avsaditya9686/Earthquake-Tsunami-Analysis)
