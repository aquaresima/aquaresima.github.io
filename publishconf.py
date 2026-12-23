# This file is only used if you use `make publish` or
# explicitly specify it as your config file.

import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *

# If your site is available via HTTPS, make sure SITEURL begins with https://
SITEURL = "https://aquaresima.github.io"
RELATIVE_URLS = False

FEED_ALL_ATOM = "feeds/all.atom.xml"
CATEGORY_FEED_ATOM = "feeds/{slug}.atom.xml"

# Keep False: output/vodkalaterra has no source in content/ and would be lost
DELETE_OUTPUT_DIRECTORY = False

# Visitor counts without cookies (https://www.goatcounter.com).
# Use the "yourcode" part of yourcode.goatcounter.com; empty means no analytics.
# Set here, not in pelicanconf.py, so local previews are never counted.
GOATCOUNTER_CODE = "aquaresima"