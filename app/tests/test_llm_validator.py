from app.pipeline.llm.validator import get_rejection_reason


def test_long_sentence():
    topic = 'pizza, mexican'
    sentence = """Pizza is my favorite foot, I can't survive a day without a nice slice of pizza ba ba ba ba ba. I
    How do I even make this sentence longer hmmmmmmmmm.
    """
    assert get_rejection_reason(sentence, topic).startswith('Sentence is too long')


def test_short_sentence():
    topic = 'pizza, mexican'
    sentence = 'Pizza'
    assert get_rejection_reason(sentence, topic).startswith('Sentence is too short')


def test_banned_words():
    topic = 'Pizza, TACO'
    sentence = "I'm guaranteed you love pizza isn't that right"
    assert get_rejection_reason(sentence, topic).startswith('Contains banned words')


def test_common_words():
    topic = 'MBA degree, ally'
    sentence = "I'm sure you love all types of pizza"
    assert get_rejection_reason(sentence, topic) == "Topic and description have no words in common"


def test_normal_sentence():
    topic = 'pizza hamburger'
    sentence = "I'm sure you love all types of pizza, isn't that right Kevin?"
    assert get_rejection_reason(sentence, topic) is None