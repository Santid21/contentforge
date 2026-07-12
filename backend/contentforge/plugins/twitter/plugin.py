from contentforge.builders import TwitterPromptBuilder
from contentforge.plugins.base import Plugin


class TwitterPlugin(Plugin):
    name = "twitter"

    def __init__(self):
        self.builder = TwitterPromptBuilder()

    async def build_prompt(
        self,
        prompt: str,
    ) -> str:
        return self.builder.build(prompt)
