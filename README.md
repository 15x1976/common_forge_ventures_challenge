# Pipeline Challenge (starwars Version)

## Setup
1. Install dependencies:
```bash
pip install openai fastapi uvicorn requests pandas
```

2. Set your OpenAI key:
```bash
export OPENAI_API_KEY="your_key_here"
```

3. Run the extraction process:
```bash
python extract_starwars.py
```

4. Run the trasnformation process:
```bash
python transform_starwars.py
```

5. Run the enrichment process:
```bash
python enrich_starwars.py
```

6. Run the service:
```bash
python serve_api.py
```

7. Access API:
http://127.0.0.1:8000/enriched
