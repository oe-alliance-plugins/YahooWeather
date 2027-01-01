from Screens.Setup import Setup


class YahooWeatherSetup(Setup):
	"""The settings, the entries are in setup.xml. For skinners: config, footnote and description are widgets, Title, key_red and key_green are sources."""

	skin = """
	<screen name="YahooWeatherSetup" position="center,center" size="820,406" resolution="1280,720" flags="wfNoBorder" backgroundColor="#00101a26">
		<widget source="Title" render="Label" position="24,14" size="772,46" font="Regular;30" foregroundColor="#00ffffff" backgroundColor="#00101a26" valign="center" noWrap="1" transparent="1" zPosition="2" />
		<widget name="config" position="24,76" size="772,168" itemHeight="42" font="Regular;22" secondfont="Regular;22" foregroundColor="#00ffffff" backgroundColor="#00101a26" foregroundColorSelected="#00ffffff" backgroundColorSelected="#00305070" scrollbarMode="showOnDemand" zPosition="2" />
		<widget name="footnote" position="24,254" size="772,26" font="Regular;18" foregroundColor="#00ffd060" backgroundColor="#00101a26" valign="center" transparent="1" zPosition="2" />
		<widget name="description" position="24,284" size="772,66" font="Regular;18" foregroundColor="#0090a4b8" backgroundColor="#00101a26" valign="top" transparent="1" zPosition="2" />
		<eLabel position="24,364" size="5,26" backgroundColor="#00d02020" zPosition="1" />
		<widget source="key_red" render="Label" position="35,364" size="246,26" font="Regular;18" foregroundColor="#00ffffff" backgroundColor="#00101a26" valign="center" noWrap="1" transparent="1" zPosition="2" />
		<eLabel position="284,364" size="5,26" backgroundColor="#00209020" zPosition="1" />
		<widget source="key_green" render="Label" position="295,364" size="246,26" font="Regular;18" foregroundColor="#00ffffff" backgroundColor="#00101a26" valign="center" noWrap="1" transparent="1" zPosition="2" />
	</screen>"""

	def __init__(self, session):
		Setup.__init__(self, session, "YahooWeather", plugin="Extensions/YahooWeather", PluginLanguageDomain="YahooWeather")
		self.skinName = ["YahooWeatherSetup"]  # Otherwise the skin of the image for Setup is used.
