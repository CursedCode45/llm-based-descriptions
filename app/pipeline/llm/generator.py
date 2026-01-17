from app.dependencies import client
from openai import pydantic_function_tool
from openai.types.chat import ChatCompletionMessageParam, ChatCompletionSystemMessageParam

from app.config.settings import settings
from app.models.schemas.llm import (
    RequestGenerate,
    GeneratedOutput,
    OutputLLM
)
from app.exceptions.llm import NegativeNumVariantsError, EmptyTopicError


def generate(instructions: RequestGenerate) -> GeneratedOutput:
    if instructions.num_variants <= 0:
        raise NegativeNumVariantsError("Number of variants must be greater than 0")

    if not instructions.topic:
        raise EmptyTopicError("Topic cannot be empty")

    most_recent_error = None
    for i in range(settings.llm_max_retries):
        try:


            llm_prompt = f"""Write short sentences with these instructions:
            - Topic: {instructions.topic}
            - Context: {instructions.context}
            - Tone: {instructions.tone}
            - Length must be {settings.sentence_min_len} and {settings.sentence_max_len} characters
            - You MUST mention a word in: {instructions.topic.lower()}
            - Never use any of these words: {', '.join([x.lower() for x in settings.banned_keywords])}
            - Output a list with {instructions.num_variants} sentences
            """

            system_message: ChatCompletionSystemMessageParam = {
                "role": "system",
                "content": "Write a list of short one sentence description"
            }

            messages: list[ChatCompletionMessageParam] = [
                system_message,
                {"role": "user", "content": llm_prompt}
            ]

            tool = pydantic_function_tool(OutputLLM)
            response = client.chat.completions.parse(
                model=settings.openai_model,
                messages=messages,
                tools=[tool],
                tool_choice=tool,
                temperature=0.4
            )

            llm_structured_output: OutputLLM = response.choices[0].message.tool_calls[0].function.parsed_arguments
            return GeneratedOutput(sentences=llm_structured_output.sentences)

        except Exception as e:
            most_recent_error = e
            print(f'Failed Attempt: {i+1} Error during generation of {instructions.topic}: {e}')

    raise most_recent_error