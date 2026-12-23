# Sabbath Sermons

The app includes 52 original Sabbath sermon outlines for 2027, in English and
Kiswahili. Each entry has a Sabbath date, topic, Bible reading references, and
an explanation of the passage and its application. Scripture text is not
reproduced.

Generate the series with `python3 scripts/build_sermons.py`. The generated
asset is `app/assets/sermons/2027.json`. The content validator checks the
weekly Sabbath dates and verifies every English and Kiswahili passage against
the bundled Bible editions.

These are original study outlines, not official denominational sermons.
