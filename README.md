# Machine Learning Practice

A personal learning repository for Python data work, classical machine learning, and LangChain experiments. The code is organized as small scripts and examples rather than a single installable application.

## What's inside

- `Numpy_Practice/` - NumPy fundamentals, advanced topics, and exercises.
- `Pandas_Practice/` - DataFrame practice with CSV datasets.
- `HousingPrices_ML.py` and `Iris_ML.py` - introductory machine-learning experiments.
- `LangChain/Models/` - language models, chat models, and embeddings.
- `LangChain/Prompts/`, `Chains/`, and `Runnables/` - prompt formatting and composition patterns.
- `LangChain/Structured_Output/` - TypedDict, Pydantic, JSON, and output-parser examples.
- `LangChain/RAG/` - document loading, text splitting, vector stores, and retrievers.
- `LangChain/Tools/` and `YoutubeChatbot.py` - tool and transcript-based experiments.

## Setup

Use a virtual environment from the repository root:

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    python -m pip install -r LangChain/requirements.txt

The requirements file is a pinned environment snapshot. Some examples use optional provider or integration packages that may not be listed there yet. Check the imports in the specific script you want to run and add any missing direct dependencies to the requirements file.

## API credentials

Some LangChain examples call external model providers and require provider API credentials. Store only the keys needed for the examples you run in a local `.env` file. Do not commit `.env`, API keys, or other credentials.

## Running an example

Run commands from the repository root. For example:

    python Iris_ML.py
    python "LangChain/Chains/simple_chain.py"
    python "LangChain/RAG/1_DocumentLoaders/1_TextLoader.py"

Some scripts require API credentials, local sample files, or external services. Read the top of each script before running it.

## Data and generated files

Only include datasets and documents whose licenses permit redistribution. A personal copy of a book or dataset does not by itself grant permission to publish it in this repository.

The downloaded book PDFs are not included in the cleaned archive. Refer to the publishers' pages instead:

- [Introduction to Machine Learning with Python](https://www.oreilly.com/library/view/introduction-to-machine/9781449369880/)
- [Practical Machine Learning with H2O](https://www.oreilly.com/library/view/practical-machine-learning/9781491964590/)

Vector-store databases are generated from source documents and should generally be rebuilt locally rather than committed. Add the generated Chroma directory to `.gitignore`:

    LangChain/Chroma_DB_For_Vector_Store/

## Project status

This is a learning repository. Examples may be experimental, provider-specific, or require updates as packages and APIs change.
