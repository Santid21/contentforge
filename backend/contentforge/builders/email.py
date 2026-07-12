from contentforge.builders.base import PromptBuilder


class EmailPromptBuilder(PromptBuilder):
    def build(
        self,
        prompt: str,
    ) -> str:

        return f"""
Write a professional email.

Subject:

{prompt}

The email should be polite, concise and professional.
"""
