from contentforge.builders import YouTubePromptBuilder
from contentforge.plugins.base import Plugin


class YouTubePlugin(Plugin):
    name = "youtube"

    def __init__(self):
        self.builder = YouTubePromptBuilder()

    async def build_prompt(
        self,
        prompt: str,
    ) -> str:
        return self.builder.build(prompt)
