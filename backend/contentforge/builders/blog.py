from contentforge.builders.base import PromptBuilder


class BlogPromptBuilder(PromptBuilder):
    """
    Construye prompts para artículos de blog.
    """

    def build(
        self,
        prompt: str,
    ) -> str:

        return f"""
You are an expert technical writer.

Write a complete blog article about:

{prompt}

The article should include:

- A title
- An introduction
- Multiple sections
- A conclusion

Use professional language.
"""
