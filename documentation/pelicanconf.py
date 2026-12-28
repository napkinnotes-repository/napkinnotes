#!/usr/bin/env python 
# -*- coding: utf-8 -*- 
from __future__ import unicode_literals
import os

AUTHOR = ""
SITENAME = "Napkin Notes"
SITESUBTITLE = ""
SITEURL = "https://napkinnotes.es"
RELATIVE_URLS = False


PATH = "content"

# Regional Settings
TIMEZONE = "Europe/Madrid"
DATE_FORMATS = {
    "es": "%d de %B de %Y",
}
DEFAULT_LANG = "es"
LOCALE = (
    "es_ES.UTF-8",
    "es_ES.utf8",
    "es_ES",
    "Spanish_Spain.1252",
)
MESES_ES = {
    1: "enero",
    2: "febrero",
    3: "marzo",
    4: "abril",
    5: "mayo",
    6: "junio",
    7: "julio",
    8: "agosto",
    9: "septiembre",
    10: "octubre",
    11: "noviembre",
    12: "diciembre",
}


def fecha_es(date):
    return f"{date.day} de {MESES_ES[date.month]} de {date.year}"


JINJA_FILTERS = {
    "fecha_es": fecha_es,
}
# Plugins and extensions
MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.admonition": {},
        "markdown.extensions.codehilite": {"css_class": "highlight"},
        "markdown.extensions.extra": {},
        "markdown.extensions.meta": {},
        "markdown.extensions.toc": {"permalink": " "},
    }
    
}

PLUGIN_PATHS = ["plugins"]
PLUGINS = [
    "extract_toc",
    "liquid_tags.img",
    "liquid_tags.include_code",
    "neighbors",
    "related_posts",
    "render_math",
    "series",
    "share_post",
    "tipue_search",
    "yaml_metadata",
]
MATH_JAX = {
    "auto_insert": True,
}


# Appearance
THEME = "../"
TYPOGRIFY = True
DEFAULT_PAGINATION = 10

# Defaults
DEFAULT_CATEGORY = "Miscellaneous"
USE_FOLDER_AS_CATEGORY = True
WITH_FUTURE_DATES = True
ARTICLE_URL = "{slug}"
PAGE_URL = "{slug}"
PAGE_SAVE_AS = "{slug}.html"
TAGS_URL = "tags"
CATEGORIES_URL = "categories"
ARCHIVES_URL = "archives"
SEARCH_URL = "search"
EXPLORAR_URL = "explorar"
NOSOTROS_URL = "about"
# Feeds
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
CATEGORY_FEED_ATOM = None
CATEGORY_FEED_RSS = None

# Social
SOCIAL = (
    ("RSS", SITEURL + "/feeds/all.atom.xml"),
    ("Instagram", "https://www.instagram.com/napk.innotes", "Napkin Notes en Instagram"),
    ("X", "https://x.com/napkiinnotes", "Napkin Notes en X"),
)
# Elegant theme
STATIC_PATHS = ["theme/images", "images", "extra","interactive", "extra/_redirects", "code", "articulos/template_articulos", "pages/cientifica_del_mes/imagenes"]

ARTICLE_EXCLUDES = ['interactive']
PAGE_EXCLUDES = ['interactive']

#metadata de netlify
"""EXTRA_PATH_METADATA = {
    "extra/custom-about.css": {"path": "theme/custom-about.css"},
    "extra/custom.css": {"path": "theme/css/custom.css"},
    "extra/_redirects": {"path": "_redirects"},
}"""

EXTRA_PATH_METADATA = {
    "extra/custom-about.css": {"path": "theme/custom-about.css"},
    "extra/custom.css": {"path": "theme/css/custom.css"},
    "extra/robots.txt": {"path": "robots.txt"},
    "extra/sitemap.xml": {"path": "sitemap.xml"},
    "theme/images/nn_logo.png": {"path": "favicon.png"},
}

#problema con indexacion en google
"""if os.environ.get("CONTEXT") == "production":
    STATIC_PATHS.append("extra/robots.txt")
    EXTRA_PATH_METADATA["extra/robots.txt"] = {"path": "robots.txt"}

    STATIC_PATHS.append("extra/sitemap.xml")
    EXTRA_PATH_METADATA["extra/sitemap.xml"] = {"path": "sitemap.xml"}
else:
    STATIC_PATHS.append("extra/robots_deny.txt")
    EXTRA_PATH_METADATA["extra/robots_deny.txt"] = {"path": "robots.txt"}
"""

STATIC_PATHS.append("extra/robots.txt")
EXTRA_PATH_METADATA["extra/robots.txt"] = {"path": "robots.txt"}

DIRECT_TEMPLATES = ["index", "tags", "categories", "archives", "search", "explorar", "404"]
TAG_SAVE_AS = ""
AUTHOR_URL = "autor/{slug}"
AUTHOR_SAVE_AS = "autor/{slug}.html"
CATEGORY_SAVE_AS = ""
USE_SHORTCUT_ICONS = True

# Elegant Labels
SOCIAL_PROFILE_LABEL = "Stay in Touch"
RELATED_POSTS_LABEL = "Keep Reading"
SHARE_POST_INTRO = "Like this post? Share on:"
COMMENTS_INTRO = "So what do you think? Did I miss something? Is any part unclear? Leave your comments below."

# Email Subscriptions
EMAIL_SUBSCRIPTION_LABEL = "Get New Release Alert"
EMAIL_FIELD_PLACEHOLDER = "Enter your email..."
SUBSCRIBE_BUTTON_TITLE = "Notify me"

FREELISTS_NAME = "oracle-l"
FREELISTS_FILTER = True

# SMO
X_USERNAME = "napkiinnotes"
X_PROFILE_URL = "https://twitter.com/napkiinnotes"
TWITTER_USERNAME = "napkiinnotes"
FEATURED_IMAGE = SITEURL + "/theme/images/nn_logo.png"
CONTACT_EMAIL = "napkiin.notes@proton.me"
INSTAGRAM_USERNAME = "napk.innotes"
INSTAGRAM_PROFILE_URL = "https://www.instagram.com/napk.innotes"
# Legal
SITE_LICENSE = """Contenido publicado bajo licencia <a rel="license nofollow noopener noreferrer"
    href="http://creativecommons.org/licenses/by/4.0/" target="_blank">
    Creative Commons Atribución 4.0 Internacional</a>."""
#HOSTED_ON = {"name": "GitHub Pages", "url": "https://pages.github.com/"}

# SEO
SITE_DESCRIPTION = (
    "Napkin Notes es un blog-revista de divulgación científica en español para quienes "
    "disfrutan entendiendo la ciencia detrás de preguntas curiosas, cotidianas o inesperadas. "
    "Publicamos contenidos con explicaciones claras, rigurosas y visuales sobre diferentes "
    "disciplinas científicas."
)

# Share links at bottom of articles
# Supported: twitter, facebook, hacker-news, reddit, linkedin, email
SHARE_LINKS = [("twitter", "Twitter"), ("facebook", "Facebook"), ("email", "Email")]

# Landing Page
PROJECTS_TITLE = ""
PROJECTS = []

LANDING_PAGE_TITLE = "Napkin Notes"

AUTHORS = {
    "Duvier Suárez Fontanella": {
        "url": "https://produccioncientifica.usal.es/investigadores/819473/detalle",
        "role": "Creador, Desarrollador Web",
        "blurb": "Físico teórico y curioso incorregible, dedicado a rastrear las leyes secretas que gobiernan tanto al cosmos como a los detalles más triviales de la vida diaria. Sus textos buscan lo mismo que la antigua Fundación: preservar el conocimiento, iluminar lo oculto y demostrar que incluso en una servilleta puede comenzar una nueva era científica.",
        "avatar": "images/duvier.png",
        "caricature": "images/duvier_caricatura.png",
        "articles_url": "autor/duvier-suarez-fontanella",
    },
    "Gretel Quintero Angulo": {
        "url": "https://www.linkedin.com/in/gretel-quintero-angulo/?originalSubdomain=de",
        "role": "Editora Jefa",
        "blurb": "Gretel observa el mundo con la precisión de quien ha sido educada en el método científico y la sensibilidad de quien encuentra en la escritura una forma de interpretar lo cotidiano. Es doctora en física, pero su curiosidad no se restringe a la ciencia: aspira a un conocimiento más amplio, construido desde la complementariedad y las relaciones entre distintas ramas del saber, donde las disciplinas no se excluyen, sino que se iluminan entre sí. Su trabajo combina pensamiento crítico y voz propia, explorando las estructuras —visibles e invisibles— que moldean nuestras vidas.",
        "avatar": "images/gretel.png",
        "caricature": "images/gretel_caricatura.png",
        "articles_url": "autor/gretel-quintero-angulo",
    },
    "David Figueruelo Hernán": {
        "url": "https://inspirehep.net/authors/1869776?ui-citation-summary=true",
        "role": "Editor, Desarrollador Web Jefe",
        "blurb": "Doctor en cosmología que busca comprender el universo y el rol de la materia y energía oscuras en él. Interesado las ecuaciones y las preguntas fundamentales: qué significa entender en física y qué es  <strong>verdad</strong> al observar solo una fracción mínima del cosmos. Trabaja interpretando las pistas que el universo nos deja en forma de datos, intentando averiguar qué historias encajan con ellas y cuáles no. Financiación: Personal investigador doctor de la UPV/EHU (2024).",
        "avatar": "images/david.jpg",
        "caricature": "images/david_caricatura.png",
        "articles_url": "autor/david-figueruelo-hernan",       
    },
    "Gabriel Sánchez Pérez": {
        "url": "https://www.linkedin.com/in/gasape21/",
        "role": "Editor, Responsable de Redes Sociales",
        "blurb": "Gabriel es profesor e investigador del Departamento de Matemática Aplicada de la Universidad Pontificia de Comillas, doctor en física teórica, y un explorador obsesionado con la arquitectura matemática que sostiene el tejido del universo. En sus textos, se propone un desafío constante: traducir la complejidad de la física y la geometría a un lenguaje accesible, sin sacrificar ni un ápice de elegancia ni de rigor. Su enfoque busca desentrañar cómo las leyes fundamentales dan forma a nuestra realidad, convirtiendo abstracciones matemáticas en puentes hacia una comprensión profunda de la naturaleza.", 
        "avatar": "images/gabriel.jpeg",
        "caricature": "images/gabriel_caricatura.png",
        "articles_url": "autor/gabriel-sanchez-perez",       
    },
    "Paz Albares Vicente": {
        "url": "https://portalcientifico.upm.es/es/ipublic/researcher/338845",
        "role": "Editora",
        "blurb": "Paz es doctora en Física, especializada en Física Matemática, exploradora de ecuaciones no lineales y de los patrones que de ellas emergen donde menos se esperan. Modeliza fenómenos complejos e intenta descubrir y entender qué estructuras se esconden detrás, combinando la física con herramientas y el lenguaje de las matemáticas. De mente curiosa, está convencida de que tan importante es hacerse preguntas como buscar sus respuestas. Y a veces, todo comienza con una idea escrita en la cara de una servilleta.",
        "avatar": "images/paz.jpg",
        "caricature": "images/paz_caricatura.png",
        "articles_url": "autor/paz-albares-vicente",       
    },
     "María Pérez Garrote": {
        "url": "https://produccioncientifica.usal.es/investigadores/1222882/detalle",
        "role": "Editora",
        "blurb": "María es estudiante de doctorado en cosmología, y le apasiona intentar desentrañar los misterios del cosmos y de la vida en general. Su trabajo consiste en estudiar los ingredientes fundamentales que conforman el universo, y de qué manera interactúan para dar lugar a las formaciones de galaxias que observamos hoy en día. Sus textos aspiran a arrojar un poco de luz sobre ese sector todavía oscuro del universo, despertando la curiosidad y el pensamiento crítico en quienes se acercan a explorarlo.",
        "avatar": "images/maria.jpeg",
        "caricature": "images/maria_caricatura.png",
        "articles_url": "autor/maria-perez-garrote",        
    },
     "Ruchika": {
        "url": "https://produccioncientifica.usal.es/investigadores/1999168/detalle",
        "role": "Colaboradora",
        "blurb": "La Dra. Ruchika es investigadora postdoctoral en la Universidad de Salamanca, tras haber trabajado en la Universidad La Sapienza de Roma y en el IIT Bombay. Le fascinan las grandes preguntas sobre el universo y estudia cómo las galaxias se alejan, se agrupan y forman la estructura cósmica a gran escala. Su investigación conecta la observación del cielo con la física fundamental, explorando dos de los grandes misterios actuales: la materia oscura y la energía oscura. Lo que más la entusiasma es descubrir qué son realmente estos ingredientes invisibles del cosmos y distinguir las señales verdaderamente nuevas de los efectos producidos por errores de medición.",  
        "avatar": "images/Ruchika.jpeg",
        "articles_url": "autor/ruchika",       
    },
      "David Barba González": {
        "url": "https://www.linkedin.com/in/david-barba-gonz%C3%A1lez-854101215/",
        "role": "Editor",
        "blurb": "David es doctor en astrofísica, y actualmente trabaja como investigador postdoctoral en la Universidad Hebrea de Jerusalén. Es experto en metalurgia galáctica, es decir, en las propiedades de los sólidos y líquidos más densos y poderosos del universo, que se encuentran en los corazones de estrellas muertas. Su trabajo de investigación intenta entender cómo podemos aprender más de estos materiales a través de observaciones astronómicas, tanto a través de la luz como de otros mensajeros, como neutrinos u ondas gravitacionales.",
        "avatar": "images/barba.jpeg",
        "caricature": "images/barba_caricatura.png",
        "articles_url": "autor/david-barba-gonzalez",       
    },
    "Diego Martín González": {
        "url": "https://gracus.usal.es/member.php?id=24",
        "role": "Colaborador",
        "blurb": "Diego Martín González es un estudiante de doctorado en la Universidad de Salamanca, está interesado en la formación de las primeras estrellas, galaxias y agujeros negros supermasivos en el universo temprano. Particularmente en la influencia de poblaciones de agujeros negros primordiales sobre estos procesos. El doctorando está financiado por con una beca del Fondo Social Europeo Plus, Programa Operativo de Castilla y León, Consejería de Educación, Junta de Castilla y León",
        "avatar": "images/Diego.png",
        "articles_url": "autor/diego-martin-gonzalez",       
    },
    "Gonzalo Matias Romano": {
        "url": "https://produccioncientifica.usal.es/investigadores/2396788/detalle",
        "role": "Colaborador",
        "blurb": "Nacido contrero, criado curioso, educado científico. La micología apareció como su área de especialidad y no sorprendió a nadie más que a él mismo. La experiencia con formas de vida diferentes a la nuestra lo conmueve tanto que quiere compartir ese mundo para resignificar el nuestro.",
        "avatar": "images/gonzalo.jpeg",
        "articles_url": "autor/gonzalo-matias-romano",       
    },
    "Alejandro Peñuela Díaz": {
        "url": "https://orcid.org/0000-0002-5686-5973",
        "role": "Colaborador",
        "blurb": "Alejandro Peñuela Díaz es físico y matemático, y trabaja en la Universidad de Rostock, en Alemania. Aunque su día a día gira en torno a la ciencia, siempre ha tenido un gran interés por la historia.",
        "avatar": "images/alejandro.jpeg",
        "articles_url": "autor/alejandro-penuela-diaz",       
    },
    "Lauren García Chávez": {
        "url": "https://www.irnasa.csic.es/garcia-chavez-lauren/",
        "role": "Colaborador",
        "avatar": "images/laruen.jpeg",
        "blurb": "Microbióloga de formación realizando un doctorado en microbiología de plantas en el IRNASA-CSIC. Su investigación se centra en la microbiología del suelo y en comprender cómo las comunidades de microorganismos que lo habitan contribuyen al funcionamiento de los ecosistemas, la fertilidad del suelo y el reciclaje de nutrientes. Trabaja en las dehesas mediterráneas, donde estudia cómo las condiciones ambientales y el manejo del suelo influyen en estas comunidades invisibles, pero esenciales para la vida. Además, le apasiona la virología y el papel de los microorganismos en la comprensión de nuestro mundo. Le interesa especialmente cómo su capacidad de adaptación y evolución permite reconstruir cambios del pasado y explorar cómo la vida puede responder a los desafíos del futuro, desde las transformaciones de los ecosistemas hasta el cambio climático.",
        "articles_url": "autor/lauren-garcia-chavez",       
    },
    "Gabriel J. Gil Pérez": {
        "url": "https://share.google/beDm2ZTxJeVw6ncxV",
        "role": "Colaborador",
        "blurb": "Gabriel J. Gil Pérez es doctor en física y nanociencias, y actualmente trabaja como investigador postdoctoral en la Universidad del Piemonte Orientale en Alessandria, Italia. Físico teórico de formación y trayectoria investigativa, en los últimos seis años ha expandido sus intereses intelectuales más allá de las fronteras disciplinares entre la física y la biología, e incluso entre la ciencia y la filosofía. Su colaboración con Napkin Notes es el pretexto perfecto para acelerar la digestión de ciertas ideas que de otro modo rumiaría durante años.",
        "avatar": "images/Gabriel-J-Gil.jpeg",
        "articles_url": "autor/gabriel-j-gil-perez",       
    },
     #"Elena Calle Clemente": {
    #    "url": "https://www.linkedin.com/in/elena-calle-clemente-26774b329?utm_source=share_via&utm_content=profile&utm_medium=member_ios",
    #    "role": "Colaborador",
    #    "blurb": "<strong>Elena Calle Clemente</strong> (Elenasa) es astrónoma y estudiante de Física en la Universidad de Salamanca. Vinculada a la ciencia desde pequeña, lleva más de cinco años volcada en proyectos de divulgación científica, ejerce profesionalmente como astrónoma con Astroiberia, ademas es secretaria de la asociación universitaria <strong>Supernova</strong> y lidera como pionera el proyecto de accesibilidad <strong>Clarity Blind</strong> junto a la ONCE. Apasionada de las coincidencias matemáticas y de explicar el cosmos de forma cercana y apasionante.",
    #    "avatar": "images/elena.jpeg",
    #    "articles_url": "autor/elena-calle-clemente",       
    #},
}

# Orden automático de autores por número de artículos publicados.
# Duvier queda fijo primero. El resto se ordena por artículos publicados
# dentro de su grupo visual. Para mismo número de artículos se usa el orden
# predefinido que teniamos antes.

AUTHOR_TOP_FIXED = [
    "Duvier Suárez Fontanella",
    "David Figueruelo Hernán",
    "Gretel Quintero Angulo",
]

AUTHOR_TOP_DYNAMIC = [
    "Gabriel Sánchez Pérez",
    "Paz Albares Vicente",
]

AUTHOR_BOTTOM_DYNAMIC = [
    "María Pérez Garrote",
    "Ruchika",
    "David Barba González",
    "Diego Martín González",
    "Gonzalo Matias Romano",
    "Alejandro Peñuela Díaz",
    "Elena Calle Clemente",
    "Lauren García Chávez",
    "Gabriel J. Gil Pérez"
]


def _clean_metadata_value(value):
    value = value.strip()

    # Quita comentarios YAML simples: value # comentario
    if " #" in value:
        value = value.split(" #", 1)[0].strip()

    return value.strip('"').strip("'")


def _read_md_metadata(filepath):
    metadata = {}

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except UnicodeDecodeError:
        return metadata

    if not lines or lines[0].strip() != "---":
        return metadata

    for line in lines[1:]:
        if line.strip() == "---":
            break

        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip().lower()

        if key in ("author", "status"):
            metadata[key] = _clean_metadata_value(value)

    return metadata


def _count_published_articles_by_author():
    counts = {author_name: 0 for author_name in AUTHORS.keys()}
    content_root = os.path.join(os.path.dirname(__file__), PATH)

    for root, dirs, files in os.walk(content_root):
        # No contar plantillas ni ejemplos
        if "template_articulos" in root:
            continue

        for filename in files:
            if not filename.endswith(".md"):
                continue

            filepath = os.path.join(root, filename)
            metadata = _read_md_metadata(filepath)

            author = metadata.get("author", "")
            status = metadata.get("status", "published").lower()

            # Solo cuentan los publicados. Los hidden/draft no cuentan.
            if status != "published":
                continue

            if author in counts:
                counts[author] += 1

    return counts


def _sort_author_group_by_count(author_names, counts):
    original_position = {name: index for index, name in enumerate(author_names)}

    return sorted(
        author_names,
        key=lambda name: (-counts.get(name, 0), original_position[name])
    )


_AUTHOR_ARTICLE_COUNTS = _count_published_articles_by_author()

_ORDERED_AUTHOR_NAMES = (
    AUTHOR_TOP_FIXED
    + _sort_author_group_by_count(AUTHOR_TOP_DYNAMIC, _AUTHOR_ARTICLE_COUNTS)
    + _sort_author_group_by_count(AUTHOR_BOTTOM_DYNAMIC, _AUTHOR_ARTICLE_COUNTS)
)

AUTHORS = {
    author_name: AUTHORS[author_name]
    for author_name in _ORDERED_AUTHOR_NAMES
    if author_name in AUTHORS
}


COMMENTS_INTRO = "Comentarios"

APPLAUSE_BUTTON = True
DISPLAY_PAGES_ON_MENU = False
