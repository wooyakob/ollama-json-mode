# llamas-with-a-chance-of-JSON

## Overview
This repo demonstrates running open-source LLMs locally with Ollama and producing reliable structured outputs using JSON schemas. Examples are in Python using the [Ollama Python SDK](https://github.com/ollama/ollama-python) and [LangChain ChatOllama](https://python.langchain.com/docs/integrations/chat/ollama/).

Ollama packages model weights, configuration, and data into a single artifact (via a `Modelfile`) and optimizes GPU usage. Explore available models in the [Ollama library](https://ollama.com/library).

Structured outputs let you constrain model responses to a JSON schema. Tips for reliability:
- Use Pydantic to define response schemas.
- Instruct the model to “return as JSON”.
- Set temperature to 0 for determinism. See the [Structured outputs guide](https://ollama.com/blog/structured-outputs).

## Project Structure
```text
  ├─ README.md
  ├─ requirements.txt
  ├─ llamas-with-a-chance-of.json
  ├─ llamas_with_a_chance_of_json.png
  ├─ model-JSON-outputs/
     ├─ img-description.json
     ├─ llama-lesson.json
     ├─ llama-pets.json
  ├─ notebooks/
    ├─ img-to-json.ipynb
    ├─ text-to-json.ipynb
  ├─ venv/
```

## Setup Python Virtual Environment
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Model Setup
- Install [Ollama](https://ollama.com/).
- Sufficient disk space for models (see sizes below).
- Python 3.12+ recommended.

## Pull Models
```bash
ollama pull llama3.1:8b
ollama pull llama3.2-vision:latest
```

- llama3.1:8b — [Model card](https://ollama.com/library/llama3.1)
  - Size: ~4.9 GB, Context: 128K, Input: Text
- llama3.2-vision:latest — [Model card](https://ollama.com/library/llama3.2-vision)
  - Size: ~7.8 GB, Context: 128K, Input: Text, Image

## Check Installation
```bash
ollama list
```

## Run Examples
- Open the notebooks in `notebooks/`.
- Update filepaths.
- Run the examples.

## Generate JSON Outputs
Generated structured outputs are written to `model-JSON-outputs/`. For example: `model-JSON-outputs/img-description.json`.