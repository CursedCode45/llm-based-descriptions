# LLM Based Description Generator 

---

## 1. How to setup

- Python 3.10 recommended
- I use anaconda for environments, if you don't have it you need to install it or use an alternative
- Check out the [Anaconda Download Page](https://www.anaconda.com/download) to install Anaconda.
- Create .env file inside llm-based-descriptions project
- Add these items inside .env
```
OPEN_AI_KEY=YOUR_KEY_HERE
OPEN_AI_BASE_URL= If you use a llm aggregator, if not leave it empty
```
- Get the repo
```bash
git clone https://github.com/CursedCode45/llm-based-descriptions.git
cd llm-based-descriptions
```
```bash
conda create -n llm-descriptions python=3.10 -y
conda activate llm-descriptions
pip install -r requirements.txt
```

---

## 2. How to run
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```


## 3. CURL exmaples
### Easy way to test it is by going to docs UI
- Swagger UI: http://localhost:8000/docs
- But I will also provide some curl commands.
---
```
curl -X 'POST' \
  'http://localhost:8000/generate' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "topic": "Healthy food",
  "context": "Food audience",
  "tone": "friendly, trustworthy",
  "num_variants": 5
}'
```

---
# Also added endpoint /requests

```
curl -X 'GET' \
  'http://localhost:8000/requests/1' \
  -H 'accept: application/json'
```
---

## Pushing the LLM API limits:

```
curl -X 'POST' \
  'http://localhost:8000/generate' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "topic": "Weight loss cream",
  "context": "Tiktok audience",
  "tone": "friendly, funny",
  "num_variants": 10
}'
```
---
```
curl -X 'POST' \
  'http://localhost:8000/generate' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "topic": "The difficult game: getting over it",
  "context": "twitch audience",
  "tone": "rude, funny",
  "num_variants": 50
}'
```
---
```c
curl -X 'POST' \
  'http://localhost:8000/generate' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "topic": "Pigs and cows",
  "context": "internet news",
  "tone": "rude, funny",
  "num_variants": -1
}'
```
---
## 4. Why did I use ChatGPT 5.2

 It's the newest model, it's not very expensive and the task is fairly easy, almost any model can do this so doesn't matter that much.

---

## 5. Bonus Features

- Prompt template can be changed in settings app/config/settings.py
- Added retry logic if LLM failed to generate structure output
- Added database history with GET /requests/{request_id} endpoint
- Added unit test for validation logic.
