from contentforge.builders import EmailPromptBuilder
from contentforge.plugins.base import Plugin


class EmailPlugin(Plugin):
    name = "email"

    def __init__(self):
        self.builder = EmailPromptBuilder()

    async def build_prompt(
        self,
        prompt: str,
    ) -> str:
        return self.builder.build(prompt)
