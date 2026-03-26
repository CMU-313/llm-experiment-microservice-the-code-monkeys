from mock import patch
from src.translator import translate_content


@patch('src.translator.client.chat')
def test_llm_normal_response(mock_chat):
    # 1. Test a normal non-English post
    mock_chat.return_value.message.content = '{"is_english": false, "translation": "This is a German message"}'
    is_english, translated_content = translate_content(
        "Dies ist eine Nachricht auf Deutsch")

    assert is_english == False
    assert translated_content == "This is a German message"

    # 2. Test a normal English post
    mock_chat.return_value.message.content = '{"is_english": true, "translation": "This is an English message"}'
    is_english, translated_content = translate_content(
        "This is an English message")

    assert is_english == True
    assert translated_content == "This is an English message"


@patch('src.translator.client.chat')
def test_llm_gibberish_response(mock_chat):
    # Test how the system handles malformed JSON or an unexpected string
    mock_chat.return_value.message.content = "I am an AI and I don't understand your request."
    is_english, translated_content = translate_content("Some weird input")

    # We expect our fallback logic to kick in (assume True, return original content)
    assert is_english == True
    assert translated_content == "Some weird input"
