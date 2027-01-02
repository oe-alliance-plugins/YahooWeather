from os.path import join
from urllib.error import HTTPError
from twisted.internet.threads import deferToThread

from enigma import eTimer

from Components.ActionMap import HelpableActionMap
from Components.config import config
from Components.Label import Label
from Components.Pixmap import Pixmap
from Components.Sources.StaticText import StaticText
from Screens.ChoiceBox import ChoiceBox
from Screens.HelpMenu import HelpableScreen
from Screens.MessageBox import MessageBox
from Screens.Screen import Screen
from Screens.VirtualKeyBoard import VirtualKeyBoard
from Tools.LoadPixmap import LoadPixmap

from . import PLUGINPATH, _
from .weather import yahooClient


class YahooWeather(Screen, HelpableScreen):
	"""Two views, each with one skin on a grid of 1280x720: resolution="1280,720" lets enigma2 scale it to HD, FHD and WQHD.

	For skinners: the screens are YahooWeatherFull and YahooWeatherCompact. Widgets, all of them optional:
	town, country, updated, status, icon, temperature, text, detailNames, detailValues,
	day0-9, dayIcon0-9, dayText0-9, dayHigh0-9, dayLow0-9 (compact: 0-4), only in the large view
	dayRain0-9, hour0-9, hourIcon0-9, hourTemp0-9, hourRain0-9.
	The icons are drawn in the size of their widget. The colour keys are the sources key_red, key_green and key_yellow.
	OpenViX only knows the old names halign, valign and alphatest."""

	DAYS = 10
	COMPACT_DAYS = 5
	HOURS = 10
	request = 0  # Only the answer to the last request counts, 0 for none. openATV clears the instance on closing, then this one is left.

	def __init__(self, session, weather=None):
		self.compact = config.plugins.YahooWeather.compactskin.value
		self.skin = self.compactSkin() if self.compact else self.fullSkin()
		Screen.__init__(self, session)
		HelpableScreen.__init__(self)
		self.skinName = ["YahooWeatherCompact" if self.compact else "YahooWeatherFull"]
		self.setTitle(_("Yahoo Weather"))
		self.weather = weather
		self.error = ""
		self.loading = False
		self.unitsChanged = False  # The units were changed during a request.
		self.refreshTimer = eTimer()
		self.refreshTimer.callback.append(self.refresh)
		# Rows of widgets: prefix, number of rows, then the name of each widget with its key in the weather.
		days = (("day", "day"), ("dayText", "text"), ("dayHigh", "high"), ("dayLow", "low"))
		if self.compact:
			self.rows = (("day", self.COMPACT_DAYS, days),)
		else:
			hours = (("hour", "time"), ("hourTemp", "temperature"), ("hourRain", "rain"))
			self.rows = (("day", self.DAYS, days + (("dayRain", "rain"),)), ("hour", self.HOURS, hours))
		for name in ("town", "country", "updated", "status", "temperature", "text", "detailNames", "detailValues"):
			self[name] = Label()
		self["icon"] = Pixmap()
		for prefix, count, names in self.rows:
			for index in range(count):
				self[f"{prefix}Icon{index}"] = Pixmap()
				for name in names:
					self[f"{name[0]}{index}"] = Label()
		self["key_red"] = StaticText(_("Close"))
		self["key_green"] = StaticText(_("Town"))
		self["key_yellow"] = StaticText(_("Large view") if self.compact else _("Compact view"))
		self["actions"] = HelpableActionMap(self, ["OkCancelActions", "ColorActions", "InfoActions", "MenuActions"], {
			"ok": (self.close, _("Close")),
			"cancel": (self.close, _("Close")),
			"red": (self.close, _("Close")),
			"green": (self.askTown, _("Select the town")),
			"yellow": (self.changeView, _("Change between the large and the compact view")),
			"menu": (self.openSetup, _("Settings")),
			"info": (self.showAbout, _("About Yahoo Weather"))
		}, prio=-1, description=_("Yahoo Weather"))
		self.onLayoutFinish.append(self.layoutFinished)
		self.onClose.append(self.closed)
		if not config.plugins.YahooWeather.location.value:
			self.onFirstExecBegin.append(self.askTown)

	# Skins.

	def label(self, name, position, size, font, color="00ffffff", align="left", wrap=False):
		return f'<widget name="{name}" position="{position}" size="{size}" font="Regular;{font}" foregroundColor="#{color}" backgroundColor="#00101a26" halign="{align}" valign="center" transparent="1" noWrap="{int(not wrap)}" zPosition="2" />'

	def pixmap(self, name, position, size):
		return f'<widget name="{name}" position="{position}" size="{size},{size}" alphatest="blend" zPosition="2" />'

	def panel(self, position, size):
		return f'<eLabel position="{position}" size="{size}" backgroundColor="#001c2a3a" cornerRadius="8" zPosition="0" />'

	def colorKeys(self, left, top, width):
		parts = []
		for index, (key, color) in enumerate((("key_red", "00d02020"), ("key_green", "00209020"), ("key_yellow", "00c0a010"))):
			x = left + index * width
			parts.append(f'<eLabel position="{x},{top}" size="5,26" backgroundColor="#{color}" zPosition="1" />')
			parts.append(f'<widget source="{key}" render="Label" position="{x + 11},{top}" size="{width - 14},26" font="Regular;18" foregroundColor="#00ffffff" backgroundColor="#00101a26" valign="center" noWrap="1" transparent="1" zPosition="2" />')
		return parts

	def fullSkin(self):
		grey = "0090a4b8"
		parts = [
			'<screen name="YahooWeatherFull" position="center,center" size="1280,720" resolution="1280,720" flags="wfNoBorder" backgroundColor="#00101a26">',
			self.label("town", "40,24", "700,46", 36),
			self.label("country", "40,68", "700,26", 20, grey),
			self.label("updated", "840,68", "400,26", 20, grey, "right"),
			'<widget source="global.CurrentTime" render="Label" position="1040,24" size="200,46" font="Regular;36" foregroundColor="#00ffffff" backgroundColor="#00101a26" halign="right" valign="center" transparent="1" zPosition="2"><convert type="ClockToText">Default</convert></widget>',
			self.panel("40,106", "440,434"),
			self.pixmap("icon", "56,112", 160),
			self.label("temperature", "226,122", "240,90", 72),
			self.label("text", "226,212", "240,56", 22, "00ffd060", wrap=True),
			self.label("detailNames", "64,284", "200,246", 21, grey),
			self.label("detailValues", "264,284", "200,246", 21, align="right"),
			self.panel("500,106", "740,434"),
			self.label("status", "820,678", "420,26", 18, "00ffd060", "right")
		]
		for index in range(self.DAYS):
			top = 110 + index * 43
			parts += [
				self.label(f"day{index}", f"520,{top}", "110,42", 22),
				self.pixmap(f"dayIcon{index}", f"640,{top + 1}", 40),
				self.label(f"dayText{index}", f"696,{top}", "290,42", 20, "00c8d4e0"),
				self.label(f"dayRain{index}", f"990,{top}", "80,42", 20, "0060b8ff", "right"),
				self.label(f"dayHigh{index}", f"1080,{top}", "70,42", 24, "00ffd060", "right"),
				self.label(f"dayLow{index}", f"1150,{top}", "70,42", 24, grey, "right")
			]
		parts.append(self.panel("40,552", "1200,110"))
		for index in range(self.HOURS):
			left = 40 + index * 120
			parts += [
				self.label(f"hour{index}", f"{left},556", "120,24", 18, grey, "center"),
				self.pixmap(f"hourIcon{index}", f"{left + 12},584", 46),
				self.label(f"hourTemp{index}", f"{left + 58},584", "58,46", 23),
				self.label(f"hourRain{index}", f"{left},634", "120,24", 17, "0060b8ff", "center")
			]
		return "\n".join(parts + self.colorKeys(40, 678, 260) + ["</screen>"])

	def compactSkin(self):
		grey = "0090a4b8"
		parts = [
			'<screen name="YahooWeatherCompact" position="40,15" size="380,690" resolution="1280,720" flags="wfNoBorder" backgroundColor="#18101a26">',
			self.label("town", "16,8", "348,34", 26),
			self.label("country", "16,42", "200,22", 17, grey),
			self.label("updated", "216,42", "148,22", 17, grey, "right"),
			self.pixmap("icon", "12,68", 120),
			self.label("temperature", "144,70", "220,68", 54),
			self.label("text", "144,138", "220,48", 19, "00ffd060", wrap=True),
			self.label("detailNames", "18,196", "160,184", 17, grey),
			self.label("detailValues", "178,196", "184,184", 17, align="right"),
			self.label("status", "12,620", "356,28", 16, "00ffd060")
		]
		for index in range(self.COMPACT_DAYS):
			top = 388 + index * 46
			parts += [
				f'<eLabel position="16,{top}" size="348,1" backgroundColor="#00405468" zPosition="1" />',
				self.label(f"day{index}", f"18,{top + 1}", "86,44", 18),
				self.pixmap(f"dayIcon{index}", f"104,{top + 4}", 38),
				self.label(f"dayText{index}", f"150,{top + 1}", "124,44", 15, "00c8d4e0", wrap=True),
				self.label(f"dayHigh{index}", f"274,{top + 1}", "44,44", 19, "00ffd060", "right"),
				self.label(f"dayLow{index}", f"318,{top + 1}", "44,44", 19, grey, "right")
			]
		return "\n".join(parts + self.colorKeys(12, 654, 122) + ["</screen>"])

	# Weather.

	def closed(self):
		self.request = 0
		self.refreshTimer.stop()
		self.refreshTimer.callback.remove(self.refresh)

	def startTimer(self):
		minutes = int(config.plugins.YahooWeather.refresh.value)
		if minutes:
			self.refreshTimer.start(minutes * 60000, True)
		else:
			self.refreshTimer.stop()

	def refresh(self):
		if self.execing and not self.loading:  # Not while the user selects a town.
			self.loadWeather()
		self.startTimer()

	def layoutFinished(self):
		self.startTimer()
		if self.weather:
			self.showWeather()
		else:
			self.loadWeather()

	def runInThread(self, function, argument, callback):
		self.request += 1
		request = self.request

		def finished(result):
			if request == self.request:
				self.loading = False
				callback(result)
				if self.unitsChanged and not self.loading:  # The callback can start the next request.
					self.reloadUnits()

		def failed(failure):
			print(f"[YahooWeather] Error: {failure.getTraceback()}")
			offline = failure.check(OSError) and not failure.check(HTTPError)  # HTTPError is an answer.
			self.error = _("Yahoo could not be reached.") if offline else _("Yahoo sent no usable data.")
			finished(None)

		self.loading = True
		self["status"].setText(_("Retrieving data ..."))
		deferToThread(function, argument).addCallbacks(finished, failed)

	def loadWeather(self):
		location = config.plugins.YahooWeather.location.value
		if location:
			self.runInThread(yahooClient.getWeather, location, self.weatherLoaded)
		else:
			self["status"].setText(_("Select your town with the green key."))

	def weatherLoaded(self, weather):
		if weather:
			self.weather = weather
			self.showWeather()
		else:
			self["status"].setText(self.error)

	def keepWeather(self):
		"""No new town. A search at the start has replaced the first request, so there may be no weather yet."""
		self["status"].setText("")
		if not self.weather:
			self.loadWeather()

	def setIcon(self, name, icon, pixmaps):
		instance = self[name].instance
		size = instance and (instance.size().width(), instance.size().height())
		if size and size[0]:  # A skin can leave out the widget.
			if icon and (icon, size) not in pixmaps:  # Drawing takes time and most icons are there several times.
				pixmaps[(icon, size)] = LoadPixmap(join(PLUGINPATH, "icons", f"{icon}.svg"), cached=False, width=size[0], height=size[1])
			instance.setPixmap(pixmaps.get((icon, size)))

	def showWeather(self):
		weather = self.weather
		self["status"].setText("")
		self["town"].setText(weather["town"] or config.plugins.YahooWeather.locationName.value)
		self["country"].setText(weather["country"])
		self["updated"].setText(_("Updated: %s") % weather["updated"])
		self["temperature"].setText(weather["temperature"])
		self["text"].setText(weather["text"])
		self["detailNames"].setText("\n".join(x[0] for x in weather["details"]))
		self["detailValues"].setText("\n".join(x[1] for x in weather["details"]))
		pixmaps = {}
		self.setIcon("icon", weather["icon"], pixmaps)
		for prefix, count, names in self.rows:
			entries = weather[f"{prefix}s"]
			for index in range(count):  # Some towns have only 9 days, then the row of the town before must go.
				entry = entries[index] if index < len(entries) else {}
				self.setIcon(f"{prefix}Icon{index}", entry.get("icon"), pixmaps)
				for name, key in names:
					self[f"{name}{index}"].setText(entry.get(key, ""))

	def changeView(self):
		config.plugins.YahooWeather.compactskin.value = not self.compact
		config.plugins.YahooWeather.compactskin.save()
		self.close("view", None if self.unitsChanged else self.weather)

	def showAbout(self):
		from .about import YahooWeatherAbout  # Only loaded when it is opened.
		self.session.open(YahooWeatherAbout)

	# Settings.

	def openSetup(self):
		from .settings import YahooWeatherSetup  # Only loaded when it is opened.
		units = config.plugins.YahooWeather.units.value

		def closed(recursive=False, *args):
			if recursive:  # A long press on EXIT closes all screens.
				self.close()
				return
			self.startTimer()
			if units != config.plugins.YahooWeather.units.value:
				if self.loading:  # It can be a new town, do not replace that request.
					self.unitsChanged = True
				else:
					self.reloadUnits()

		self.session.openWithCallback(closed, YahooWeatherSetup)

	def reloadUnits(self):
		self.unitsChanged = False
		self.weather = None  # It has the old units, the other view must not take it over.
		self.loadWeather()

	# Selection of the town.

	def askTown(self):
		self.session.openWithCallback(self.searchTown, VirtualKeyBoard, title=_("Town or postcode:"), text=config.plugins.YahooWeather.locationName.value.split(",")[0])

	def searchTown(self, text=None):
		if text and text.strip():
			self.runInThread(yahooClient.searchTowns, text.strip(), self.townsFound)

	def townsFound(self, towns):
		if towns:
			self["status"].setText("")
			self.session.openWithCallback(self.townSelected, ChoiceBox, _("Select the town"), towns)  # The names of the arguments depend on the image.
		else:
			self["status"].setText(self.error if towns is None else _("No town found."))

	def townSelected(self, town=None):
		if town:
			self.runInThread(yahooClient.getWeather, town[1], lambda weather: self.townLoaded(town, weather))
		else:
			self.keepWeather()

	def townLoaded(self, town, weather):
		name, path, latitude, longitude = town
		if weather and not yahooClient.isSamePlace(weather, latitude, longitude):
			self.keepWeather()
			text = _("Yahoo shows the weather of another town: %s\n\nPlease search with the postcode of your town.") % ", ".join((weather["town"], weather["country"]))
			self.session.open(MessageBox, text, MessageBox.TYPE_INFO)
		else:
			if weather:  # Only a town that works replaces the old one.
				settings = config.plugins.YahooWeather
				settings.locationName.value = name
				settings.location.value = path
				settings.save()
			self.weatherLoaded(weather)
