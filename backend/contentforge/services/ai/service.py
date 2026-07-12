from datetime import datetime
from uuid import UUID
from uuid import uuid4

from contentforge.engines.ai import ai_manager
from contentforge.plugins import plugin_manager
from contentforge.repositories import content_repository
from contentforge.schemas import GeneratedContent


class AIService:
    """
    Servicio encargado de coordinar plugins,
    proveedores y almacenamiento.
    """

    async def generate(
        self,
        provider_name: str,
        plugin_name: str,
        prompt: str,
        user_id: UUID,
    ) -> GeneratedContent:

        provider = ai_manager.get(provider_name)

        plugin = plugin_manager.get(plugin_name)

        content = await plugin.generate(
            provider,
            prompt,
        )

        generated = GeneratedContent(
            id=uuid4(),
            user_id=user_id,
            plugin=plugin_name,
            provider=provider_name,
            prompt=prompt,
            content=content,
            created_at=datetime.now(),
        )

        await content_repository.save(
            generated,
        )

        return generated


ai_service = AIService()
