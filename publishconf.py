# Production settings, used by `make publish` and the CI workflow.
# Everything is inherited from pelicanconf.py; only overrides go here.

import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *

SITEURL = 'https://nabais.eu'
RELATIVE_URLS = False

FEED_DOMAIN = SITEURL
FEED_ALL_ATOM = 'feeds/all.atom.xml'

DELETE_OUTPUT_DIRECTORY = True
