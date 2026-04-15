from __future__ import annotations

import re
from dataclasses import dataclass

from groq import Groq

from clean_code_bot.config import DEFAULT_MODEL, require_api_key
from clean_code_bot.prompts import SYSTEM_PROMPT, build_user_prompt
from clean_code_bot.sanitizer import SanitizedSource, wrap_for_prompt


@dataclass(frozen=True)
class RefactorResult:
    full_message: str
    refactored_code: str | None


_REFACTORED_BLOCK = re.compile(
    r"<<<REFACTORED_CODE_START>>>\s*\n(.*?)\n\s*<<<REFACTORED_CODE_END>>>",
    re.DOTALL,
)


def extract_refactored_code(message: str) -> str | None:
    match = _REFACTORED_BLOCK.search(message.strip())
    if not match:
        return None
    return match.group(1).strip("\n")


def refactor_source(
    sanitized: SanitizedSource,
    *,
    language_hint: str | None,
    model: str | None = None,
) -> RefactorResult:
    client = Groq(api_key=require_api_key())
    wrapped = wrap_for_prompt(sanitized)
    user_content = build_user_prompt(
        language_hint=language_hint, wrapped_user_source=wrapped
    )

    completion = client.chat.completions.create(
        model=model or DEFAULT_MODEL,
        temperature=0.2,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_content},
        ],
    )

    choice = completion.choices[0].message
    text = (choice.content or "").strip()
    return RefactorResult(full_message=text, refactored_code=extract_refactored_code(text))
