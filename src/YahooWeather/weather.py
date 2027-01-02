from gzip import decompress
from html import unescape
from json import JSONDecoder, loads
from re import DOTALL, IGNORECASE, findall, search, sub
from time import strftime
from unicodedata import normalize
from urllib.parse import quote
from urllib.request import Request, urlopen

from Components.config import config

from . import _


class YahooClient:
	"""Yahoo has no open weather interface any more. The page weather.yahoo.com carries its data as JSON, that is read here.
	Everything in this class that uses the network blocks, call it in a thread."""

	BASE_URL = "https://weather.yahoo.com"
	TIMEOUT = 20
	OWN_TEXTS = {"de": "de-de", "fr": "fr-fr"}  # The languages of Yahoo besides English.
	edition = "en-ca"

	def download(self, path):
		request = Request(f"{self.BASE_URL}/{path}", headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "gzip"})
		with urlopen(request, timeout=self.TIMEOUT) as response:
			data = response.read()
			if response.headers.get("Content-Encoding") == "gzip":
				data = decompress(data)
		return data.decode("utf-8", "replace")

	def getEdition(self):
		language = config.osd.language.value
		units = config.plugins.YahooWeather.units.value
		if units in ("en-us", "en-gb"):  # Yahoo ties the units to the page.
			edition = units
		elif units == "metric":
			edition = self.OWN_TEXTS.get(language[:2], "en-ca")
		elif language == "en_US":
			edition = "en-us"  # Fahrenheit and miles.
		elif language == "en_GB":
			edition = "en-gb"  # Celsius and miles.
		else:
			edition = self.OWN_TEXTS.get(language[:2], "en-ca")  # Celsius and kilometres.
		return edition

	# Search of a town.

	def slug(self, text):
		text = normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
		return sub(r"[^a-z0-9]+", "-", text).strip("-")

	def searchTowns(self, text):
		"""Returns a list of (name to show, path of the page, latitude, longitude)."""
		postcode = [text] if text.isdigit() else []  # Yahoo mixes up towns with the same name, the postcode in the path is exact.
		towns = []
		for suggestion in loads(self.download(f"_atmos/api/search-assist/locations/?query={quote(text)}")).get("suggestions") or []:
			location = suggestion["location"]
			country, region, town = (location.get(x) or {} for x in ("country", "region", "town"))
			if town.get("name") and country.get("code"):
				path = "/".join(self.slug(x) for x in (country["code"], region.get("code") or region.get("name") or country["code"], town["name"], *postcode))
				name = ", ".join(x for x in (town["name"], region.get("name"), country.get("name")) if x)
				if path not in [x[1] for x in towns]:
					towns.append((name, path, town.get("latitude"), town.get("longitude")))
		return towns

	def isSamePlace(self, weather, latitude, longitude):
		"""Yahoo shows the biggest town of a name when it does not find the right one."""
		pairs = ((weather["latitude"], latitude), (weather["longitude"], longitude))
		return all(abs(x[0] - x[1]) < 0.3 for x in pairs if None not in x)

	# Weather of a town.

	def number(self, value):
		try:
			number = str(round(float(value)))
		except (TypeError, ValueError):
			number = ""
		return number

	def degrees(self, value):
		number = self.number(value)
		return f"{number}°" if number else ""

	def percent(self, value):
		number = self.number(str(value).rstrip("%"))
		return f"{number} %" if number else ""

	def clock(self, text):
		"""The English pages have "8:17 AM", only a box in English (US) keeps that. No strptime: its %p needs a language with AM and PM."""
		if config.osd.language.value != "en_US":
			match = search(r"^(\d+)(?::(\d+))?\s*([ap])\.?m", text, IGNORECASE)
			if match:
				hour = int(match.group(1)) % 12 + (12 if match.group(3) in "pP" else 0)
				text = f"{hour:02}:{match.group(2) or '00'}"
			else:
				text = {"Noon": "12:00", "Midnight": "00:00"}.get(text, text)
		return text

	def clean(self, entry):
		"""Yahoo writes special values with a $: "$-0" is a zero, "$undefined" and references like "$81:props" are no values."""
		entry = {key: 0 if x == "$-0" else x for key, x in entry.items()}
		return {key: x for key, x in entry.items() if x is not None and not (isinstance(x, str) and x.startswith("$"))}

	def jsonAfter(self, data, marker, begin=""):
		"""The first JSON value behind the marker that starts with "begin", None without one."""
		position = data.find(marker + begin)
		return JSONDecoder(object_hook=self.clean).raw_decode(data, position + len(marker))[0] if position >= 0 else None

	def condition(self, text):
		text = text.replace("\u00ad", "")  # Soft hyphens.
		if self.edition.startswith("en"):
			text = {
				"Clear": _("Clear"),
				"Cloudy": _("Cloudy"),
				"Cold": _("Cold"),
				"Dreary": _("Overcast"),
				"Flurries": _("Snow flurries"),
				"Fog": _("Fog"),
				"Frigid": _("Cold"),
				"Freezing rain": _("Freezing rain"),
				"Hazy moonlight": _("Haze"),
				"Hazy sunshine": _("Haze"),
				"Hot": _("Hot"),
				"Ice": _("Ice"),
				"Intermittent clouds": _("Intermittent clouds"),
				"Mostly clear": _("Mostly clear"),
				"Mostly cloudy": _("Mostly cloudy"),
				"Mostly cloudy with flurries": _("Snow flurries"),
				"Mostly cloudy with showers": _("Showers"),
				"Mostly cloudy with snow": _("Snow"),
				"Mostly cloudy with thunderstorms": _("Thunderstorms"),
				"Mostly sunny": _("Mostly sunny"),
				"Partly cloudy": _("Partly cloudy"),
				"Partly cloudy with showers": _("Scattered showers"),
				"Partly cloudy with thunderstorms": _("Scattered thunderstorms"),
				"Partly sunny": _("Partly sunny"),
				"Partly sunny with flurries": _("Snow flurries"),
				"Partly sunny with showers": _("Scattered showers"),
				"Partly sunny with thunderstorms": _("Scattered thunderstorms"),
				"Rain": _("Rain"),
				"Rain and snow": _("Rain and snow"),
				"Showers": _("Showers"),
				"Sleet": _("Sleet"),
				"Snow": _("Snow"),
				"Sunny": _("Sunny"),
				"Thunderstorms": _("Thunderstorms"),
				"Windy": _("Windy")
			}.get(text, text)
		return text

	def icon(self, name):
		"""Names of Yahoo like "HeavyRainDay" or "PartlyCloudyNight" to the names of the files in the directory icons."""
		sky = "moon" if "Night" in name else "sun" if any(x in name for x in ("Day", "Sun", "Hot")) else ""
		kinds = (
			("storm", ("Lightning", "Thunder", "Storm")),
			("sleet", ("Sleet", "Ice", "Freezing", "Hail", "RainSnow", "RainAndSnow")),
			("snow", ("Snow", "Flurr", "Blizzard")),
			("rain", ("Rain", "Shower", "Drizzle")),
			("fog", ("Fog", "Haz", "Smok", "Dust")),
			("wind", ("Wind", "Tornado", "Hurricane")),
			("cold", ("Cold",)),
			("cloud", ("Cloud", "Partly", "Dreary"))
		)
		kind = next((x[0] for x in kinds if any(part in name for part in x[1])), "")
		if kind in ("fog", "wind", "cold"):
			sky = ""
		return "_".join(x for x in (sky, kind) if x) or "na"

	def dayName(self, index, text):
		if self.edition.startswith("en"):
			if index < 2:
				text = _("Tomorrow") if index else _("Today")
			else:  # "Wed 30"
				weekday, number = text.split(" ", 1) if " " in text else (text, "")
				text = f"{_(weekday)} {number}".strip()
		return text

	def summary(self, page):
		"""The values that are only in the text of the page. The page is still useful without them."""
		start = page.find('id="summary-card"')
		card = page[start:start + 30000] if start >= 0 else ""
		values = {}
		for key, pattern in (
			("feelsLike", r"RealFeel[^<\d-]*(-?\d+)"),
			("sunrise", r'aria-label="Sunrise".*?<p[^>]*>(.*?)</p>'),
			("sunset", r'aria-label="Sunset".*?<p[^>]*>(.*?)</p>')
		):
			match = search(pattern, card, DOTALL)
			values[key] = unescape(sub(r"<[^>]*>", "", match.group(1))).strip() if match else ""
		return values

	def details(self, data, winds, summary):
		"""Returns a list of (name, value), without the values that are missing."""
		conditions = self.jsonAfter(data, '"conditions":', '{"airQuality":') or {}
		conditions["humidity"] = self.jsonAfter(data, '"conditionType":"humidity","condition":')  # Only a reference in the conditions.
		wind = winds[0] if winds else {}

		def value(key):
			entry = conditions.get(key)
			return (str(entry.get("value", "")), entry.get("unit", "")) if isinstance(entry, dict) and "value" in entry else ("", "")

		details = (
			(_("Feels like"), self.degrees(summary["feelsLike"])),
			(_("Wind"), " ".join(x for x in (self.number(wind.get("speed")), wind.get("unit"), wind.get("text", "").partition(" ")[2]) if x)),
			(_("Humidity"), self.percent(value("humidity")[0])),
			(_("Pressure"), " ".join(value("barometricPressure"))),
			(_("Visibility"), " ".join(value("visibility"))),
			(_("UV index"), value("uv")[0]),
			(_("Sunrise"), self.clock(summary["sunrise"])),
			(_("Sunset"), self.clock(summary["sunset"]))
		)
		return [x for x in details if x[1].strip()]

	def getWeather(self, path):
		self.edition = self.getEdition()
		page = self.download(path if self.edition == "en-us" else f"{self.edition}/{path}")
		data = "".join(loads(f'"{x}"') for x in findall(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)</script>', page, DOTALL))
		forecasts = self.jsonAfter(data, '"dailyForecasts":')
		if not isinstance(forecasts, list) or not forecasts:
			raise ValueError("no forecast in the page")
		location = self.jsonAfter(data, '"currentLocation":', '{"displayName"') or {}
		town = location.get("displayName", "")  # "Neustadt, 07806", but also "Wien, Österreich".
		if location.get("type") != "POSTAL_CODE":
			town = location.get("town", {}).get("name", town)
		country = location.get("region" if path.startswith("us/") else "country", {})
		days = []
		for index, forecast in enumerate(forecasts):
			chances = [self.percent(x.get("probabilityOfPrecipitation")) for x in forecast.get("precipitationForecasts", ())]
			days.append({
				"day": self.dayName(index, forecast.get("date", "")),
				"icon": self.icon(forecast.get("icon", "")),
				"text": self.condition(forecast.get("iconLabel", "")),
				"high": self.degrees(forecast.get("highTemperature")),
				"low": self.degrees(forecast.get("lowTemperature")),
				"rain": max(chances, key=lambda x: int(x[:-2] or 0), default="")  # Without the " %".
			})
		# The list of the hours also has rows for sunrise and sunset.
		hours = [x for forecast in forecasts[:2] for x in forecast.get("conditionsForecasts", ()) if x.get("icon") not in ("Sunrise", "Sunset")]
		now = hours[0] if hours else forecasts[0]
		return {
			"town": town,
			"country": country.get("name", ""),
			"latitude": location.get("latitude"),
			"longitude": location.get("longitude"),
			"updated": strftime("%H:%M"),
			"temperature": self.degrees(now.get("temperature")) or days[0]["high"],
			"text": self.condition(now.get("iconLabel", "")),
			"icon": self.icon(now.get("icon", "")),
			"details": self.details(data, forecasts[0].get("windForecasts"), self.summary(page)),
			"days": days,
			"hours": [{
				"time": self.clock(x.get("time", "")),
				"icon": self.icon(x.get("icon", "")),
				"temperature": self.degrees(x.get("temperature")),
				"rain": self.percent(x.get("probabilityOfPrecipitation"))
			} for x in hours[1:]]
		}


yahooClient = YahooClient()
