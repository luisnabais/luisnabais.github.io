"""Minimal bilingual support for this site, on top of Pelican's built-in translations.

Pelican already links articles and pages that share a slug but differ in
`Lang`, and writes the non-default ones to *_LANG_SAVE_AS. What it does not do
is produce listings (blog index, category and tag pages) in the other
languages. This plugin:

* writes those listings under `<lang>/` for every language in SITE_LANGS
  other than DEFAULT_LANG, passing `lang` to the templates;
* adds Jinja filters the theme uses to pick the right language:
    - `in_lang(article, lang)`  -> the article's translation in `lang`, or itself
    - `tr(key, lang)`           -> UI string from I18N_STRINGS
    - `tr_label(name, lang)`    -> translated category/tag name (LABELS), or name
    - `lang_date(date, lang)`   -> date formatted with built-in month names,
                                    so the build does not depend on OS locales
"""

from pelican import signals

MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July",
           "August", "September", "October", "November", "December"],
    "pt": ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
           "agosto", "setembro", "outubro", "novembro", "dezembro"],
}
DATE_PATTERNS = {"en": "{d} {m} {y}", "pt": "{d} de {m} de {y}"}


def _filters(settings):
    strings = settings.get("I18N_STRINGS", {})
    labels = settings.get("LABELS", {})
    default = settings["DEFAULT_LANG"]

    def in_lang(content, lang):
        if content.lang == lang:
            return content
        for translation in getattr(content, "translations", []):
            if translation.lang == lang:
                return translation
        return content

    def tr(key, lang):
        return strings.get(lang, {}).get(key) or strings.get(default, {}).get(key, key)

    def tr_label(name, lang):
        return labels.get(str(name), {}).get(lang, str(name))

    def lang_date(date, lang):
        lang = lang if lang in MONTHS else default
        return DATE_PATTERNS[lang].format(d=date.day, m=MONTHS[lang][date.month - 1], y=date.year)

    return {"in_lang": in_lang, "tr": tr, "tr_label": tr_label, "lang_date": lang_date}


def add_filters(generator):
    generator.env.filters.update(_filters(generator.settings))


def write_listings(generator, writer):
    settings = generator.settings
    default = settings["DEFAULT_LANG"]
    relative = settings["RELATIVE_URLS"]

    for lang in settings.get("SITE_LANGS", [default]):
        if lang == default:
            continue
        prefix = f"{lang}/"

        index_path = settings["BLOG_INDEX_SAVE_AS"]
        writer.write_file(
            prefix + index_path, generator.get_template("blog_index"), generator.context,
            relative, url=prefix + index_path, articles=generator.articles,
            dates=generator.dates, template_name="blog_index", lang=lang)

        if settings.get("CATEGORY_SAVE_AS"):
            for cat, articles in generator.categories:
                writer.write_file(
                    prefix + cat.save_as, generator.get_template("category"),
                    generator.context, relative, url=prefix + cat.url, category=cat,
                    articles=articles, template_name="category", lang=lang)

        if settings.get("TAG_SAVE_AS"):
            for tag, articles in generator.tags.items():
                writer.write_file(
                    prefix + tag.save_as, generator.get_template("tag"),
                    generator.context, relative, url=prefix + tag.url, tag=tag,
                    articles=articles, template_name="tag", lang=lang)


def register():
    signals.generator_init.connect(add_filters)
    signals.article_writer_finalized.connect(write_listings)
