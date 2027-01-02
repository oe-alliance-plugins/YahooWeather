# Loaded at the start of enigma2: only the settings and the entry in the menus. The rest is in the other modules.
from Components.config import ConfigSelection, ConfigSubsection, ConfigText, ConfigYesNo, config
from Plugins.Plugin import PluginDescriptor

from . import _

config.plugins.YahooWeather = ConfigSubsection()
config.plugins.YahooWeather.compactskin = ConfigYesNo(default=True)
config.plugins.YahooWeather.location = ConfigText(default="", fixed_size=False)  # Path of the page, for example "de/by/nuremberg".
config.plugins.YahooWeather.locationName = ConfigText(default="", fixed_size=False)
config.plugins.YahooWeather.startView = ConfigSelection(default="last", choices=[("last", _("Last used")), ("large", _("Large view")), ("compact", _("Compact view"))])
config.plugins.YahooWeather.units = ConfigSelection(default="auto", choices=[("auto", _("By language")), ("metric", "°C, km/h"), ("en-gb", "°C, mph"), ("en-us", "°F, mph")])
config.plugins.YahooWeather.refresh = ConfigSelection(default="0", choices=[("0", _("Off"))] + [(x, _("%s minutes") % x) for x in ("15", "30", "60")])
config.plugins.YahooWeather.extensionsMenu = ConfigYesNo(default=True)


def main(session, **kwargs):
	settings = config.plugins.YahooWeather
	view = settings.startView.value
	if view != "last":
		settings.compactskin.value = view == "compact"
	openView(session)


def openView(session, weather=None):
	from .ui import YahooWeather  # Only loaded when the plugin is opened, not at the start of enigma2.

	def closed(reason=None, weather=None):
		if reason == "view":  # The other view has a skin of its own.
			openView(session, weather)

	session.openWithCallback(closed, YahooWeather, weather)


def Plugins(**kwargs):
	where = [PluginDescriptor.WHERE_PLUGINMENU]
	if config.plugins.YahooWeather.extensionsMenu.value:
		where.append(PluginDescriptor.WHERE_EXTENSIONSMENU)
	return PluginDescriptor(name=_("Yahoo Weather"), description=_("Weather forecast for 10 days"), where=where, icon="plugin.png", fnc=main)
