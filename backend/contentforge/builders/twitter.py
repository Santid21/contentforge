from contentforge.builders.base import PromptBuilder


class TwitterPromptBuilder(PromptBuilder):

    def build(
        self,
        prompt: str,
    ) -> str:

        return f"""
Create an engaging Twitter/X post.

Topic:

{prompt}

Maximum length: 280 characters.
"""