from Components.ConfigList import ConfigListScreen
from Components.config import config, getConfigListEntry
from Components.Label import Label
from Components.Sources.StaticText import StaticText
from Screens.HelpMenu import HelpableScreen
from Screens.Screen import Screen

from . import _


class YahooWeatherSetup(ConfigListScreen, Screen, HelpableScreen):
	"""The settings. For skinners: title is a label, config the list, key_red and key_green are sources."""

	skin = """
	<screen name="YahooWeatherSetup" position="center,center" size="820,360" resolution="1280,720" flags="wfNoBorder" backgroundColor="#00101a26">
		<widget name="title" position="24,14" size="772,46" font="Regular;30" foregroundColor="#00ffffff" backgroundColor="#00101a26" valign="center" noWrap="1" transparent="1" zPosition="2" />
		<widget name="config" position="24,76" size="772,210" itemHeight="42" font="Regular;22" secondfont="Regular;22" foregroundColor="#00ffffff" backgroundColor="#00101a26" foregroundColorSelected="#00ffffff" backgroundColorSelected="#00305070" scrollbarMode="showOnDemand" zPosition="2" />
		<eLabel position="24,316" size="5,26" backgroundColor="#00d02020" zPosition="1" />
		<widget source="key_red" render="Label" position="35,316" size="246,26" font="Regular;18" foregroundColor="#00ffffff" backgroundColor="#00101a26" valign="center" noWrap="1" transparent="1" zPosition="2" />
		<eLabel position="284,316" size="5,26" backgroundColor="#00209020" zPosition="1" />
		<widget source="key_green" render="Label" position="295,316" size="246,26" font="Regular;18" foregroundColor="#00ffffff" backgroundColor="#00101a26" valign="center" noWrap="1" transparent="1" zPosition="2" />
	</screen>"""

	def __init__(self, session):
		Screen.__init__(self, session)
		HelpableScreen.__init__(self)
		title = _("Yahoo Weather settings")
		self.setTitle(title)
		self["title"] = Label(title)
		self["key_red"] = StaticText(_("Cancel"))
		self["key_green"] = StaticText(_("Save"))
		settings = config.plugins.YahooWeather
		ConfigListScreen.__init__(self, [
			getConfigListEntry(_("View at the start"), settings.startView),
			getConfigListEntry(_("Units"), settings.units),
			getConfigListEntry(_("Automatic update"), settings.refresh),
			getConfigListEntry(_("Show in the extensions menu") + " *", settings.extensionsMenu)  # Enigma2 offers a restart for entries with a *.
		], session=session, fullUI=True)

	def createSummary(self):
		return None  # The normal summary with the title, the one of ConfigListScreen needs the widgets of Setup.
