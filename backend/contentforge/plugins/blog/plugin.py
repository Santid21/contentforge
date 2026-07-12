from contentforge.builders import BlogPromptBuilder
from contentforge.plugins.base import Plugin


class BlogPlugin(Plugin):
    name = "blog"

    def __init__(self):
        self.builder = BlogPromptBuilder()

    async def build_prompt(
        self,
        prompt: str,
    ) -> str:
        return self.builder.build(prompt)
