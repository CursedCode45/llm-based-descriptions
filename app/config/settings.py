import os
from dotenv import load_dotenv


load_dotenv()


class Settings:
    def __init__(
            self,
            openai_model,
            openai_api_key,
            openai_base_url,
            llm_max_retries,
            sentence_min_len,
            sentence_max_len,
            banned_keywords,
            llm_prompt,
            llm_temperature,
        ):
        self.openai_model = openai_model
        self.openai_api_key = openai_api_key
        self.openai_base_url = openai_base_url
        self.llm_max_retries = llm_max_retries
        self.sentence_min_len = sentence_min_len
        self.sentence_max_len = sentence_max_len
        self.banned_keywords = banned_keywords
        self.llm_prompt = llm_prompt
        self.llm_temperature = llm_temperature

    @classmethod
    def create(cls):
        api_key = os.getenv("OPEN_AI_KEY")
        base_url = os.getenv("OPEN_AI_BASE_URL") if os.getenv("OPEN_AI_BASE_URL") else None
        model = "gpt-5.2"

        # LLM generate settings
        llm_max_retries = 3
        sentence_min_len = 10
        sentence_max_len = 120
        banned_keywords = ['scam', 'miracle', 'guaranteed', 'cure', 'free', 'secret', 'instant']
        llm_prompt = 'Write short sentences with these instructions:'
        llm_temperature = 1

        if not api_key:
            raise ValueError("You need an OpenAI API key")

        return cls(
            openai_model=model,
            openai_api_key=api_key,
            openai_base_url=base_url,
            llm_max_retries=llm_max_retries,
            sentence_min_len=sentence_min_len,
            sentence_max_len=sentence_max_len,
            banned_keywords=banned_keywords,
            llm_prompt=llm_prompt,
            llm_temperature=llm_temperature,
        )


settings = Settings.create()