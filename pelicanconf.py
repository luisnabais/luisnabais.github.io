# Site Information
AUTHOR = 'Luís Nabais'
SITENAME = 'Luís Nabais'
SITETITLE = 'Luís Nabais'
SITESUBTITLE = ' 🇵🇹 DevOps engineer focused on observability, Linux specialist.<br />Passionate about Open Source, running, fitness, electric mobility and travelling.'
SITEDESCRIPTION = 'DevOps engineer focused on observability, Linux specialist. Passionate about Open Source, running, fitness, electric mobility and travelling.'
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

# Favicons and web manifest are served from the site root
EXTRA_PATH_METADATA = {
    f'extra/{name}': {'path': name}
    for name in ['favicon.ico', 'favicon.svg', 'apple-touch-icon.png',
                 'icon-192.png', 'icon-512.png', 'site.webmanifest']
}

# Brand (nabAIs): logo in the sidebar and image for link previews
SITE_WORDMARK = 'nabais-logo.svg'   # in themes/nabais/static/img/
OG_IMAGE = 'images/og-image.png'

PAGE_URL = '{slug}.html'
PAGE_SAVE_AS = '{slug}.html'
ARTICLE_URL = 'blog/{slug}.html'
ARTICLE_SAVE_AS = 'blog/{slug}.html'

# Translations (same Slug, different Lang) live under /<lang>/
PAGE_LANG_URL = '{lang}/{slug}.html'
PAGE_LANG_SAVE_AS = '{lang}/{slug}.html'
ARTICLE_LANG_URL = '{lang}/blog/{slug}.html'
ARTICLE_LANG_SAVE_AS = '{lang}/blog/{slug}.html'

# Category and tag listings (the PT versions are written by plugins/i18n_lists.py)
CATEGORY_URL = 'blog/category/{slug}.html'
CATEGORY_SAVE_AS = 'blog/category/{slug}.html'
TAG_URL = 'blog/tag/{slug}.html'
TAG_SAVE_AS = 'blog/tag/{slug}.html'

# Disable features
AUTHOR_SAVE_AS = ''
AUTHORS_SAVE_AS = ''
CATEGORIES_SAVE_AS = ''
TAGS_SAVE_AS = ''
INDEX_SAVE_AS = ''

# Feed Settings
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Languages
# English is the default (served at /); every other language lives under /<lang>/.
# A post or page is translated by creating a second file with the same Slug
# and a different Lang. UI strings and category/tag names are translated below.
PLUGIN_PATHS = ['plugins']
PLUGINS = ['i18n_lists', 'trip_charts']
TRIP_DATA_PATH = 'data/trips'  # used by plugins/trip_charts.py
SITE_LANGS = ['en', 'pt']

I18N_STRINGS = {
    'en': {
        'lang_name': 'English',
        'home': 'Home',
        'blog': 'Blog',
        'subtitle': SITESUBTITLE,
        'description': SITEDESCRIPTION,
        'all_posts': '← All posts',
        'no_posts': 'No posts yet.',
        'last_updated': 'Last updated',
        'category': 'Category',
        'tag': 'Tag',
        'toggle_theme': 'Toggle light/dark theme',
        'switch_lang': 'Language',
        'found_issue': 'Found an issue?',
        'let_me_know': 'Let me know',
        'licensed': 'Licensed under the',
    },
    'pt': {
        'lang_name': 'Português',
        'home': 'Início',
        'blog': 'Blog',
        'subtitle': ' 🇵🇹 DevOps engineer focado em observabilidade, especialista em Linux.<br />Apaixonado por Open Source, corrida, fitness, mobilidade elétrica e viagens.',
        'description': 'DevOps engineer focado em observabilidade, especialista em Linux. Apaixonado por Open Source, corrida, fitness, mobilidade elétrica e viagens.',
        'all_posts': '← Todos os posts',
        'no_posts': 'Ainda não há posts.',
        'last_updated': 'Atualizado a',
        'category': 'Categoria',
        'tag': 'Tag',
        'toggle_theme': 'Alternar tema claro/escuro',
        'switch_lang': 'Idioma',
        'found_issue': 'Encontraste algum problema?',
        'let_me_know': 'Avisa-me',
        'licensed': 'Licenciado sob a',
    },
}

# Category and tag names as shown in each language (key = name used in posts)
LABELS = {
    'Electric Mobility': {'pt': 'Mobilidade Elétrica'},
    'road-trip': {'pt': 'viagem'},
    'charging': {'pt': 'carregamento'},
}

# Navigation: (I18N_STRINGS key, path relative to the language root)
LINKS = (
    ('home', ''),
    ('blog', 'blog/'),
)

SOCIAL = (
    ("linkedin", "https://linkedin.com/in/luisnabais"),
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