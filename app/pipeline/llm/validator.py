from app.models.schemas.llm import GeneratedOutput, ValidatedOutput, ValidatedOutputList, Summary
from app.config.settings import settings
import re


def contains_word(sentence: str, word: str) -> bool:
    pattern = r'\b' + re.escape(word) + r'\b'
    return bool(re.search(pattern, sentence, re.IGNORECASE))

def get_rejection_reason(sentence: str, topic: str):
    rejection_reason = None
    sentence_length = len(sentence)

    if sentence_length < settings.sentence_min_len:
        rejection_reason = f"Sentence is too short: {sentence_length} characters"
        return rejection_reason

    if sentence_length > settings.sentence_max_len:
        rejection_reason = f"Sentence is too long: {sentence_length} characters"
        return rejection_reason


    banned_word_found = []
    for banned_word in settings.banned_keywords:
        if contains_word(sentence, banned_word):
            banned_word_found.append(banned_word)

    if banned_word_found:
        rejection_reason = f"Contains banned words: [{', '.join(list(set(banned_word_found)))}]"
        return rejection_reason

    wors_in_sentence = [x.lower() for x in re.findall(r'\b\w+\b', sentence)]
    words_in_topic = [x.lower() for x in re.findall(r'\b\w+\b', topic)]

    # Check if they have words in common
    if not(set(wors_in_sentence) & set(words_in_topic)):
        rejection_reason = f"Topic and description have no words in common"
        return rejection_reason


    return rejection_reason



def validate(llm_output: GeneratedOutput, topic: str) -> ValidatedOutputList:
    total_sentences = len(llm_output.sentences)
    total_passed = 0
    total_failed = 0
    output = []

    for sentence in llm_output.sentences:
        rejection_reason = get_rejection_reason(sentence, topic)
        status = 'failed' if rejection_reason else 'passed'

        if rejection_reason:
            total_failed += 1
        else:
            total_passed += 1

        output.append(ValidatedOutput(
            text=sentence,
            status=status,
            rejection_reason=rejection_reason,
        ))

    return ValidatedOutputList(
        validated_output=output,
        summary=Summary(
            total=total_sentences,
            passed=total_passed,
            failed=total_failed,
        )
    )

