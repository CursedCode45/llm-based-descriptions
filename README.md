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
git clone <your-repo-url> 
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
