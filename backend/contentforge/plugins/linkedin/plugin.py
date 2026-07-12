from contentforge.builders import LinkedInPromptBuilder
from contentforge.plugins.base import Plugin


class LinkedInPlugin(Plugin):
    name = "linkedin"

    def __init__(self):
        self.builder = LinkedInPromptBuilder()

    async def build_prompt(
        self,
        prompt: str,
    ) -> str:
        return self.builder.build(prompt)
