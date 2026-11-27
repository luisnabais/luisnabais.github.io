# Site Information
AUTHOR = 'Luís Nabais'
SITENAME = 'Luís Nabais'
SITETITLE = 'Luís Nabais'
SITESUBTITLE = ' 🇵🇹 DevOps engineer, Linux specialist and trainer.<br />Passionate about Open Source, running, bodyweight fitness and travelling.'
SITEDESCRIPTION = 'DevOps engineer, Linux specialist and trainer. Passionate about Open Source, running, bodyweight fitness and travelling.'
SITELOGO = 'images/profile.png'

# Locale and Timezone
TIMEZONE = 'Europe/Lisbon'
DEFAULT_LANG = 'en'

# Theme Settings
THEME = 'themes/nabais'

# Paths and URLs
PATH = 'content'
PAGE_PATHS = ['pages']
ARTICLE_PATHS = ['blog']
STATIC_PATHS = ['images', 'extra']

PAGE_URL = '{slug}.html'
PAGE_SAVE_AS = '{slug}.html'
ARTICLE_URL = 'blog/{slug}.html'
ARTICLE_SAVE_AS = 'blog/{slug}.html'

# Disable features
AUTHOR_SAVE_AS = ''
AUTHORS_SAVE_AS = ''
CATEGORY_SAVE_AS = ''
CATEGORIES_SAVE_AS = ''
TAG_SAVE_AS = ''
TAGS_SAVE_AS = ''
INDEX_SAVE_AS = ''

# Feed Settings
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Navigation
LINKS = (
    ('Home', '/'),
    ('Blog', '/blog'),
)

SOCIAL = (
    ("linkedin", "https://linkedin.com/in/luisnabais"),
    ("mastodon", "https://mastodon.social/@luisnabais"),
    ("x-twitter", "https://x.com/luis_nabais"),
    ("github",   "https://github.com/luisnabais"),
    ("gitlab",   "https://gitlab.com/luisnabais"),
    ("codeberg", "https://codeberg.org/luisnabais"),
)

# Referral links: shown next to the social icons, but not marked as
# profiles (rel="me"). Format: (Font Awesome brand icon, URL, label)
REFERRALS = (
    ("tesla", "https://ts.la/lus825169", "Tesla referral"),
)

# Templates
# The home page is content/pages/about.md (save_as: index.html),
# so only the blog index is generated as a direct template.
DIRECT_TEMPLATES = ['blog_index']
BLOG_INDEX_SAVE_AS = 'blog/index.html'

# Development: links are root-relative so the site works on localhost.
# Production values live in publishconf.py.
SITEURL = ''