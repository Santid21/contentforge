from contentforge.plugins.base import Plugin


class PluginManager:
    """
    Administra todos los plugins registrados.
    """

    def __init__(self):
        self.plugins: dict[str, Plugin] = {}

    def register(self, plugin: Plugin) -> None:
        self.plugins[plugin.name] = plugin

    def get(self, name: str) -> Plugin:
        plugin = self.plugins.get(name)

        if plugin is None:
            raise ValueError(f"Plugin '{name}' not found.")

        return plugin

    def available(self) -> list[str]:
        return list(self.plugins.keys())


plugin_manager = PluginManager()
