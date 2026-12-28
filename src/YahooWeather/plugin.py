# Loaded at the start of enigma2: only the settings and the entry in the menus. The rest is in the other modules.
from Components.config import ConfigSubsection, ConfigText, ConfigYesNo, config
from Plugins.Plugin import PluginDescriptor

from . import _

config.plugins.YahooWeather = ConfigSubsection()
config.plugins.YahooWeather.compactskin = ConfigYesNo(default=True)
config.plugins.YahooWeather.location = ConfigText(default="", fixed_size=False)  # Path of the page, for example "de/by/nuremberg".
config.plugins.YahooWeather.locationName = ConfigText(default="", fixed_size=False)


def main(session, weather=None, **kwargs):
	from .ui import YahooWeather  # Only loaded when the plugin is opened, not at the start of enigma2.

	def closed(reason=None, weather=None):
		if reason == "view":  # The other view has a skin of its own.
			main(session, weather=weather)

	session.openWithCallback(closed, YahooWeather, weather)


def Plugins(**kwargs):
	return PluginDescriptor(name=_("Yahoo Weather"), description=_("Weather forecast for 10 days"), where=[PluginDescriptor.WHERE_PLUGINMENU, PluginDescriptor.WHERE_EXTENSIONSMENU], icon="plugin.png", fnc=main)
