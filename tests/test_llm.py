from clean_code_bot.llm import extract_refactored_code


def test_extract_refactored_code_finds_block() -> None:
    msg = """## Step 1
ok

<<<REFACTORED_CODE_START>>>
print("hi")
<<<REFACTORED_CODE_END>>>
"""
    assert extract_refactored_code(msg) == 'print("hi")'


def test_extract_refactored_code_missing_returns_none() -> None:
    assert extract_refactored_code("no delimiters here") is None
