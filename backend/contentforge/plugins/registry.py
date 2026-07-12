from contentforge.plugins.manager import plugin_manager

from contentforge.plugins.blog import BlogPlugin
from contentforge.plugins.email import EmailPlugin
from contentforge.plugins.linkedin import LinkedInPlugin
from contentforge.plugins.twitter import TwitterPlugin
from contentforge.plugins.youtube import YouTubePlugin


def register_default_plugins():

    plugin_manager.register(BlogPlugin())
    plugin_manager.register(EmailPlugin())
    plugin_manager.register(LinkedInPlugin())
    plugin_manager.register(TwitterPlugin())
    plugin_manager.register(YouTubePlugin())
