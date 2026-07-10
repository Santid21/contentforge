from contentforge.builders.base import PromptBuilder


class LinkedInPromptBuilder(PromptBuilder):

    def build(
        self,
        prompt: str,
    ) -> str:

        return f"""
Create a professional LinkedIn post.

Topic:

{prompt}

The post should:

- Be engaging
- Use a professional tone
- Include a call to action
- Use short paragraphs
"""