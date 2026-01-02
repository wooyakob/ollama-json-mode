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

## Ollama Structured Output → Free API (`ollama_to_api.py`)
This script demonstrates an end-to-end flow:

- **Generate** a *schema-constrained* JSON object using a local Ollama model.
- **Validate** the model output with Pydantic.
- **POST** that JSON payload to a free public API (JSONPlaceholder).
- **Save** both the generated JSON and the API response to `model-JSON-outputs/`.

### Prerequisites
- Ollama installed and running locally (the script checks `http://localhost:11434/api/tags`).
- The model pulled locally (default is `llama3.1:8b`):

```bash
ollama pull llama3.1:8b
```

### How it works
- **Schema definition (Pydantic)**
  - The script defines `Geo`, `Address`, `Company`, and `User` Pydantic models.
  - These models match the shape expected by the JSONPlaceholder `/users` endpoint.

- **Structured generation (Ollama)**
  - `generate_user_with_ollama(prompt, model="llama3.1:8b")` calls `ollama.chat(...)` with:
    - `format=User.model_json_schema()` to constrain output to the `User` JSON schema.
    - `temperature=0` to keep outputs deterministic.
  - The response is parsed and validated with `User.model_validate_json(...)`.

- **POST to API**
  - `post_to_api(user)` serializes the validated model (`user.model_dump()`) and POSTs it to:
    - `https://jsonplaceholder.typicode.com/users`
  - JSONPlaceholder is a fake API: it returns a realistic response, but does not persist data.

- **Outputs written to disk**
  - `save_outputs(...)` writes:
    - `model-JSON-outputs/ollama-generated-user.json`
    - `model-JSON-outputs/api-response-user.json`
  - The script also runs a second example and saves:
    - `model-JSON-outputs/ollama-generated-user-2.json`
    - `model-JSON-outputs/api-response-user-2.json`

### Run it
With your virtualenv activated and dependencies installed:

```bash
python ollama_to_api.py
```

If Ollama isn’t running, the script will exit early with instructions to start it.

## Generate JSON Outputs
Generated structured outputs are written to `model-JSON-outputs/`. For example: `model-JSON-outputs/img-description.json`.