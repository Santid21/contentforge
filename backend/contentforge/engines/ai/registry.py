from contentforge.engines.ai.manager import ai_manager

from contentforge.providers.ai.mock import MockAIProvider


def register_default_providers():

    ai_manager.register(MockAIProvider())