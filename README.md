

# <p align="center">YahooWeather Plugin for Enigma2 (E²)</p>

<p align="center">
  <a href="https://github.com/oe-alliance-plugins/YahooWeather"><img alt="Repository size" src="https://img.shields.io/github/repo-size/oe-alliance-plugins/YahooWeather.svg"></a>
  <a href="https://visitorbadge.io/status?path=https://github.com/oe-alliance-plugins/YahooWeather"><img alt="Views" src="https://api.visitorbadge.io/api/visitors?path=https://github.com/oe-alliance-plugins/YahooWeather&label=Views&countColor=blue&style=flat"></a>
  <a href="https://visitorbadge.io/status?path=https://github.com/oe-alliance-plugins/YahooWeather"><img alt="Visitors today" src="https://api.visitorbadge.io/api/daily?path=https://github.com/oe-alliance-plugins/YahooWeather&label=Visitors%20Today&countColor=blue&style=flat"></a>
</p>

---

### 📦 Overview

Shows the weather of Yahoo: the current weather, the next hours and a forecast for 10 days.

**Key features**
- **Large view** and **compact view**, change with the yellow key. One skin per view, scaled by Enigma2 to HD, FHD and WQHD.
- **Town**: green key, search by name or postcode.
- **Settings**: MENU key, with the view at the start, the units, the automatic update (off, 15, 30 or 60 minutes) and the entry in the extensions menu.
- **About**: INFO key, with version, license, authors and source of the data.
- Yahoo mixes up towns with the same name. The plugin compares the coordinates and asks for the postcode when Yahoo shows another town.
- Texts follow the language of the box: German and French come from Yahoo, the others from the translation of the plugin.
- Units can be chosen in the settings. By default they follow the language: English (US) uses Fahrenheit and miles, English (UK) Celsius and miles, all others Celsius and kilometres.

Yahoo has shut down its open weather interface. The plugin reads the data in the page weather.yahoo.com, so a change of that page can break it.

**For skinners**

The screens are `YahooWeatherFull`, `YahooWeatherCompact`, `YahooWeatherSetup` and `YahooWeatherAbout`, the names of the widgets are at the top of `src/YahooWeather/ui.py`, `settings.py` and `about.py`. All widgets are optional, except `config`, `footnote` and `description` in `YahooWeatherSetup`.

Package: `enigma2-plugin-extensions-yahooweather`

---

<div align="center">
<table>
  <tr>
    <td><b>🏗️ Build</b></td>
    <td>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/actions/workflows/buildbot.yml"><img alt="Build" src="https://github.com/oe-alliance-plugins/YahooWeather/actions/workflows/buildbot.yml/badge.svg"></a>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/actions/workflows/compile.yml"><img alt="Compile" src="https://github.com/oe-alliance-plugins/YahooWeather/actions/workflows/compile.yml/badge.svg"></a>
      <br>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/actions/workflows/pylint.yml"><img alt="Lint" src="https://github.com/oe-alliance-plugins/YahooWeather/actions/workflows/pylint.yml/badge.svg"></a>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/actions/workflows/ruff.yml"><img alt="Ruff" src="https://github.com/oe-alliance-plugins/YahooWeather/actions/workflows/ruff.yml/badge.svg"></a>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/actions/workflows/autotag.yml"><img alt="Autotag" src="https://github.com/oe-alliance-plugins/YahooWeather/actions/workflows/autotag.yml/badge.svg"></a>
    </td>
  </tr>
  <tr>
    <td><b>🔍 Code quality</b></td>
    <td>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YahooWeather"><img alt="Quality Gate" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YahooWeather&metric=alert_status"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YahooWeather"><img alt="Reliability" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YahooWeather&metric=reliability_rating"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YahooWeather"><img alt="Security" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YahooWeather&metric=security_rating"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YahooWeather"><img alt="Maintainability" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YahooWeather&metric=sqale_rating"></a>
      <br>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YahooWeather"><img alt="Bugs" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YahooWeather&metric=bugs"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YahooWeather"><img alt="Vulnerabilities" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YahooWeather&metric=vulnerabilities"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YahooWeather"><img alt="Code smells" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YahooWeather&metric=code_smells"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YahooWeather"><img alt="Duplicated lines" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YahooWeather&metric=duplicated_lines_density"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YahooWeather"><img alt="Lines of code" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YahooWeather&metric=ncloc"></a>
    </td>
  </tr>
  <tr>
    <td><b>📦 Releases</b></td>
    <td>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/tags"><img alt="Latest version" src="https://img.shields.io/github/v/tag/oe-alliance-plugins/YahooWeather?label=Latest%20version&color=darkviolet"></a>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/releases/latest"><img alt="Release date" src="https://img.shields.io/github/release-date/oe-alliance-plugins/YahooWeather?label=From&color=darkviolet"></a>
    </td>
  </tr>
  <tr>
    <td><b>📈 Activity</b></td>
    <td>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/commits"><img alt="Last commit" src="https://img.shields.io/github/last-commit/oe-alliance-plugins/YahooWeather"></a>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/commits"><img alt="Commits per year" src="https://img.shields.io/github/commit-activity/y/oe-alliance-plugins/YahooWeather.svg?label=commits%2Fyear"></a>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/commits"><img alt="Commits per month" src="https://img.shields.io/github/commit-activity/m/oe-alliance-plugins/YahooWeather.svg?label=commits%2Fmonth"></a>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/graphs/contributors"><img alt="Contributors" src="https://img.shields.io/github/contributors/oe-alliance-plugins/YahooWeather?style=flat"></a>
    </td>
  </tr>
  <tr>
    <td><b>🤝 Community</b></td>
    <td>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/oe-alliance-plugins/YahooWeather?style=flat"></a>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/forks"><img alt="Forks" src="https://img.shields.io/github/forks/oe-alliance-plugins/YahooWeather?style=flat"></a>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/issues"><img alt="Issues" src="https://img.shields.io/github/issues/oe-alliance-plugins/YahooWeather?color=blue&style=flat"></a>
      <a href="https://github.com/oe-alliance-plugins/YahooWeather/pulls"><img alt="Pull requests welcome" src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat"></a>
    </td>
  </tr>
  <tr>
    <td><b>🧾 Project</b></td>
    <td>
      <a href="LICENSE.txt"><img alt="License GPLv2" src="https://img.shields.io/badge/License-GPLv2-blue.svg"></a>
      <img alt="Platform Enigma2" src="https://img.shields.io/badge/Platform-Enigma2-orange.svg">
      <a href="https://python.org"><img alt="Python 3" src="https://img.shields.io/badge/Python-3.x-darkviolet.svg?style=flat"></a>
    </td>
  </tr>
</table>
<a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YahooWeather"><img alt="SonarQube Cloud" src="https://sonarcloud.io/images/project_badges/sonarcloud-light.svg"></a>
</div>

---

### 📜 License Information [![License: GPL v2](https://img.shields.io/badge/License-GPLv2-blue.svg)](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html)

This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation

This plugin is released under GPLv2. See [LICENSE](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html#license-text) for full details.

---

### 🙏 Credits

**🧑‍💻 Author**
- Original by **m43c0** and **mmark**, mod by **mogli123**
- **OE-Alliance**: version 2.0 for the current page of Yahoo

**Special thanks**
- ronie: the Kodi addon [Multi Weather](https://gitlab.com/ronie/weather.multi) showed where Yahoo keeps the data and the search of the towns
- All contributors and testers
- Open source community
- Enigma2 developers

---

### 🤝 Contributing & Contact

YahooWeather is created by users for users and we welcome every contribution. There are no highly paid developers. There are only users who have seen a problem and done their best to fix it. This means YahooWeather will always need the contributions of users like you. How can you get involved?

For questions or feedback, feel free and please open an issue or contribute with a Pull Request!

Pull requests are very welcome for:
- **Coding:** Developers can help by fixing a bug, adding new features, Integration improvements, Feature enhancements
- **Localization:** Translate into your native language.
- **Helping users:** Our support process relies on enthusiastic contributors like you to help others.

Your contribution is very welcome! Follow these steps:

1. 🍴 Fork this repository
2. 🔄 Create a branch for your feature
3. 💻 Make your changes
4. ✅ Commit using conventional messages
5. 📤 Push to your branch
6. 🔍 Open a Pull Request

Enjoy and help us improve it today. :)

### 🚨 Disclaimer

The project author is not responsible for how this software is used by others. It is not intended to be used for accessing or distributing copyrighted materials without authorization.
Users are solely responsible for determining the legality of their actions.

This repository has no control over the streams, links, or the legality of the content provided by the different hosts (including all mirror sites). It is the end user's responsibility to ensure the legal use of these streams, and we strongly recommend verifying that the content complies with all applicable laws, including copyright laws and regulations of your country's jurisdiction before use.

---

### 🤝 Contributing Details

For detailed contributing guidelines including testing procedures and AI policy, please see [CONTRIBUTING.md](https://github.com/oe-alliance-plugins/.github/blob/main/docs/CONTRIBUTING.md).

---

⭐️ If you find this plugin useful, please give it a star on GitHub!
Thanks! ❤️ 💞 💖 ❤️‍🔥 💗
