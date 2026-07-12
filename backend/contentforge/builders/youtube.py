from contentforge.builders.base import PromptBuilder


class YouTubePromptBuilder(PromptBuilder):
    def build(
        self,
        prompt: str,
    ) -> str:

        return f"""
Create a complete YouTube video script.

Topic:

{prompt}

Include:

- Hook
- Introduction
- Main content
- Closing
- Call to action
"""
