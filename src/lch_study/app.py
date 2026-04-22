from __future__ import annotations

from lch_study.config import Settings
from lch_study.llm import build_llm
from lch_study.prompts.system import SHORT_REPLY_PROMPT


def run() -> str:
    settings = Settings.from_env()
    llm = build_llm(settings)
    response = llm.invoke(SHORT_REPLY_PROMPT)
    return response.content


def main() -> None:
    print(run())


if __name__ == "__main__":
    main()
