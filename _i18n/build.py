#!/usr/bin/env python3
"""Build the Catalan, Spanish and English pages of www.datarellie.com.

Edit _i18n/template.html (layout) and the STRINGS below (text), then run:

    python3 _i18n/build.py

It writes index.html (English, the default), ca/index.html and es/index.html.
Commit the generated files: GitHub Pages serves them as they are. The _i18n
folder itself is not published (Jekyll skips folders that start with "_").
"""

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.datarellie.com/"

# Order matters: it is the order of the language menu.
LANGS = {
    "en": {"path": "", "name": "English"},
    "ca": {"path": "ca/", "name": "Català"},
    "es": {"path": "es/", "name": "Español"},
}

FLAGS = {
    "ca": '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#fcdd09"/><g fill="#da121a"><rect y="1.7778" width="24" height="1.7778"/><rect y="5.3334" width="24" height="1.7778"/><rect y="8.889" width="24" height="1.7778"/><rect y="12.4446" width="24" height="1.7778"/></g></svg>',
    "es": '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#c60b1e"/><rect y="4" width="24" height="8" fill="#ffc400"/></svg>',
    "en": '<svg viewBox="0 0 24 16"><rect width="24" height="16" fill="#00247d"/><path d="M0 0 24 16M24 0 0 16" stroke="#fff" stroke-width="3.2"/><path d="M0 0 24 16M24 0 0 16" stroke="#cf142b" stroke-width="1.6"/><path d="M12 0v16M0 8h24" stroke="#fff" stroke-width="5.2"/><path d="M12 0v16M0 8h24" stroke="#cf142b" stroke-width="3"/></svg>',
}

# Plain text: build() escapes it for HTML.
STRINGS = {
    "ca": {
        "title": "Data Rellie - El teu soci per a solucions de dades i IA",
        "meta_description": "Data Rellie: enginyeria de programari per a sistemes de dades i d'aprenentatge automàtic. IA, ciència de dades, enginyeria de dades i arquitectura al núvol.",
        "skip": "Salta al contingut",
        "lang_label": "Idioma",
        "nav_toggle": "Obre o tanca el menú",
        "nav_about": "Qui som",
        "nav_trusted": "Confien en nosaltres",
        "nav_services": "Serveis",
        "nav_technologies": "Tecnologies",
        "nav_contact": "Contacte",
        "hero_1": "El teu soci",
        "hero_2": "per a solucions",
        "hero_3": "de dades i IA",
        "hero_sub": "Enginyeria de programari per a sistemes de dades i d'aprenentatge automàtic, des del primer cas de negoci fins a producció.",
        "cta_contact": "Contacta'ns",
        "cta_services": "Mira els nostres serveis",
        "about_h": "Qui som",
        "about_lead": "Amb més de 16 anys d'experiència en la indústria del programari, Data Rellie ofereix solucions innovadores de programari, dades i IA.",
        "about_p1": "Ens centrem en el client i en les dades: fem el seguiment i avaluem l'èxit sobretot amb mètriques quantitatives, però també amb informació qualitativa.",
        "about_p2": "Treballem durant tot el cicle de vida d'una solució. Des de l'anàlisi del cas de negoci amb dades fins a l'execució i la monitorització del programari en producció, passant per tot el cicle de vida del desenvolupament de programari. Estem especialitzats en solucions i operacions d'intel·ligència artificial, aprenentatge automàtic, ciència de dades i enginyeria de dades, i ens basem molt en la computació al núvol i en els pipelines de CI/CD.",
        "about_p3": "Treballem amb el sector privat i el sector públic, en diverses indústries i també en projectes orientats a la recerca, des del disseny i la implementació de solucions tecnològiques fins a la presentació d'articles de recerca a revistes i congressos.",
        "about_img_alt": "Diagrama de dades que passen de dispositius a servidors, a un model d'aprenentatge automàtic i a un quadre de comandament",
        "trusted_h": "Confien en nosaltres",
        "urv_alt": "Universitat Rovira i Virgili",
        "services_h": "Els nostres serveis",
        "services_intro": "Des de la primera pregunta sobre les teves dades fins a un sistema d'aprenentatge automàtic funcionant en producció.",
        "ml_h": "IA i aprenentatge automàtic",
        "ml_p": "T'acompanyem en la integració de solucions amb motors d'IA i LLM i durant tot el cicle de vida dels sistemes d'aprenentatge automàtic: des de la preparació de les dades, l'entrenament i l'avaluació dels models, fins al desplegament i la monitorització del sistema un cop en producció.",
        "ds_h": "Ciència i anàlisi de dades",
        "ds_p": "Els nostres serveis de ciència de dades t'ajuden a extreure coneixement valuós de les teves dades, ja sigui per respondre preguntes concretes o per informar automàticament dels teus KPI o d'aspectes concrets d'una solució. És important avalar les idees i els casos de negoci amb dades abans d'invertir-hi recursos importants. Les decisions basades en dades comporten menys riscos i menys ambigüitat.",
        "sw_h": "Desenvolupament de programari",
        "sw_p": "Oferim serveis d'enginyeria de programari com el desenvolupament a mida o l'assessorament en bones pràctiques d'enginyeria de programari, sempre amb un codi robust i fàcil de mantenir, cosa que implica proves automatitzades, pipelines de CI/CD, proves de càrrega i optimització del rendiment.",
        "de_h": "Enginyeria de dades",
        "de_p": "Construïm pipelines de dades robustos i escalables per recollir, processar i emmagatzemar les teves dades per a l'anàlisi i l'entrenament de models. També t'assessorem a definir la teva estratègia de dades perquè no només sigui una font de valor per a la teva empresa, sinó que també sigui fàcil de mantenir i d'ampliar.",
        "cloud_h": "Arquitectura al núvol",
        "cloud_p": "Som natius del núvol i t'ajudem a construir arquitectures de sistemes al núvol escalables i amb un cost ajustat. Tenim les certificacions AWS Solutions Architecture i AWS Machine Learning.",
        "tech_h": "Principals tecnologies",
        "contact_h": "Contacte",
        "contact_lead": "Explica'ns el teu projecte o com són les teves dades. Escriu-nos a:",
        "country": "Espanya",
        "map_title": "Mapa amb l'oficina de Data Rellie a Vilanova i la Geltrú",
        "eu_alt": "Cofinançat per la Unió Europea",
        "eu_text": "Data Rellie ha rebut finançament de la Unió Europea a través del programa de turisme INSPIRES.",
    },
    "es": {
        "title": "Data Rellie - Tu socio para soluciones de datos e IA",
        "meta_description": "Data Rellie: ingeniería de software para sistemas de datos y de aprendizaje automático. IA, ciencia de datos, ingeniería de datos y arquitectura en la nube.",
        "skip": "Saltar al contenido",
        "lang_label": "Idioma",
        "nav_toggle": "Abrir o cerrar el menú",
        "nav_about": "Quiénes somos",
        "nav_trusted": "Confían en nosotros",
        "nav_services": "Servicios",
        "nav_technologies": "Tecnologías",
        "nav_contact": "Contacto",
        "hero_1": "Tu socio",
        "hero_2": "para soluciones",
        "hero_3": "de datos e IA",
        "hero_sub": "Ingeniería de software para sistemas de datos y de aprendizaje automático, desde el primer caso de negocio hasta producción.",
        "cta_contact": "Contáctanos",
        "cta_services": "Ver nuestros servicios",
        "about_h": "Quiénes somos",
        "about_lead": "Con más de 16 años de experiencia en la industria del software, Data Rellie ofrece soluciones innovadoras de software, datos e IA.",
        "about_p1": "Nos centramos en el cliente y en los datos: hacemos el seguimiento y evaluamos el éxito sobre todo con métricas cuantitativas, pero también con información cualitativa.",
        "about_p2": "Trabajamos durante todo el ciclo de vida de una solución. Desde el análisis del caso de negocio con datos hasta la ejecución y la monitorización del software en producción, pasando por todo el ciclo de vida del desarrollo de software. Estamos especializados en soluciones y operaciones de inteligencia artificial, aprendizaje automático, ciencia de datos e ingeniería de datos, y nos apoyamos mucho en la computación en la nube y en los pipelines de CI/CD.",
        "about_p3": "Trabajamos con el sector privado y el sector público, en varias industrias y también en proyectos orientados a la investigación, desde el diseño y la implementación de soluciones tecnológicas hasta la presentación de artículos de investigación en revistas y congresos.",
        "about_img_alt": "Diagrama de datos que pasan de dispositivos a servidores, a un modelo de aprendizaje automático y a un cuadro de mando",
        "trusted_h": "Confían en nosotros",
        "urv_alt": "Universidad Rovira i Virgili",
        "services_h": "Nuestros servicios",
        "services_intro": "Desde la primera pregunta sobre tus datos hasta un sistema de aprendizaje automático funcionando en producción.",
        "ml_h": "IA y aprendizaje automático",
        "ml_p": "Te acompañamos en la integración de soluciones con motores de IA y LLM y durante todo el ciclo de vida de los sistemas de aprendizaje automático: desde la preparación de los datos, el entrenamiento y la evaluación de los modelos, hasta el despliegue y la monitorización del sistema una vez en producción.",
        "ds_h": "Ciencia y análisis de datos",
        "ds_p": "Nuestros servicios de ciencia de datos te ayudan a extraer conocimiento valioso de tus datos, ya sea para responder preguntas concretas o para informar automáticamente de tus KPI o de aspectos concretos de una solución. Es importante respaldar las ideas y los casos de negocio con datos antes de invertir en ellos recursos importantes. Las decisiones basadas en datos suponen menos riesgos y menos ambigüedad.",
        "sw_h": "Desarrollo de software",
        "sw_p": "Ofrecemos servicios de ingeniería de software como el desarrollo a medida o el asesoramiento en buenas prácticas de ingeniería de software, siempre con un código robusto y fácil de mantener, lo que implica pruebas automatizadas, pipelines de CI/CD, pruebas de carga y optimización del rendimiento.",
        "de_h": "Ingeniería de datos",
        "de_p": "Construimos pipelines de datos robustos y escalables para recoger, procesar y almacenar tus datos para el análisis y el entrenamiento de modelos. También te asesoramos para definir tu estrategia de datos de forma que no solo sea una fuente de valor para tu empresa, sino que también sea fácil de mantener y de ampliar.",
        "cloud_h": "Arquitectura en la nube",
        "cloud_p": "Somos nativos de la nube y te ayudamos a construir arquitecturas de sistemas en la nube escalables y con un coste ajustado. Tenemos las certificaciones AWS Solutions Architecture y AWS Machine Learning.",
        "tech_h": "Principales tecnologías",
        "contact_h": "Contacto",
        "contact_lead": "Cuéntanos tu proyecto o cómo son tus datos. Escríbenos a:",
        "country": "España",
        "map_title": "Mapa con la oficina de Data Rellie en Vilanova i la Geltrú",
        "eu_alt": "Cofinanciado por la Unión Europea",
        "eu_text": "Data Rellie ha recibido financiación de la Unión Europea a través del programa de turismo INSPIRES.",
    },
    "en": {
        "title": "Data Rellie - Your relative for data & AI solutions",
        "meta_description": "Data Rellie: software engineering for data and machine learning systems. AI, data science, data engineering and cloud architecture.",
        "skip": "Skip to content",
        "lang_label": "Language",
        "nav_toggle": "Toggle navigation",
        "nav_about": "About",
        "nav_trusted": "Trusted By",
        "nav_services": "Services",
        "nav_technologies": "Technologies",
        "nav_contact": "Contact",
        "hero_1": "Your relative",
        "hero_2": "for data & AI",
        "hero_3": "solutions",
        "hero_sub": "Software engineering for data and machine learning systems, from the first business case to production.",
        "cta_contact": "Get in touch",
        "cta_services": "See our services",
        "about_h": "About",
        "about_lead": "With over 16 years of experience in the software industry, Data Rellie provides innovative software, data and AI solutions.",
        "about_p1": "We are customer focused and data-driven: we track and assess success mostly with quantitative metrics, but also with qualitative information.",
        "about_p2": "We work throughout the whole life cycle of a solution. From analyzing the business case with data, to running and monitoring software in production, including all the software development life cycle. We specialize in artificial intelligence, machine learning, data science and data engineering solutions and operations, relying heavily on cloud computing and CI/CD pipelines.",
        "about_p3": "We work with the private and the public sector, in multiple industries and also on research-oriented projects, from the design and implementation of technological solutions to the submission of research papers to journals and conferences.",
        "about_img_alt": "Diagram of data flowing from devices to servers, a machine learning model and a dashboard",
        "trusted_h": "Trusted by",
        "urv_alt": "Rovira i Virgili University",
        "services_h": "Services we offer",
        "services_intro": "From a first question about your data to a machine learning system running in production.",
        "ml_h": "AI & machine learning",
        "ml_p": "We can support you throughout the integration of solutions with AI engines and LLMs and through the full life cycle of machine learning systems: from data preparation, model training and evaluation, to the deployment and monitoring of the system once in production.",
        "ds_h": "Data science & analytics",
        "ds_p": "Our data science services help you extract valuable insights from your data, either to answer specific questions or to report automatically on your KPIs or particular aspects of a solution. It is important to back ideas and business cases with data before investing significant resources in them. Data-driven decisions mean fewer risks and less ambiguity.",
        "sw_h": "Software development",
        "sw_p": "We offer software engineering services like custom development or advice on software engineering best practices, always with a focus on easily maintainable and robust code, which implies automated testing, CI/CD pipelines, load testing and performance optimization.",
        "de_h": "Data engineering",
        "de_p": "We build robust and scalable data pipelines to collect, process, and store your data for analytics and training purposes. We can also advise on how to define your data strategy so that it is not only a source of value for your company but also maintainable and expandable.",
        "cloud_h": "Cloud architecture",
        "cloud_p": "We are cloud native and we can help you build cost-effective and scalable system architectures in the cloud. We hold AWS Solutions Architecture and AWS Machine Learning certifications.",
        "tech_h": "Main technologies",
        "contact_h": "Contact us",
        "contact_lead": "Tell us about your project or your data. Write to us at:",
        "country": "Spain",
        "map_title": "Map showing the Data Rellie office in Vilanova i la Geltrú",
        "eu_alt": "Co-funded by the European Union",
        "eu_text": "Data Rellie has received funding from the European Union through the INSPIRES tourism programme.",
    },
}


def lang_switch(current, root):
    """The flag pill: a <details> showing the current language, opening a menu of all."""
    s = STRINGS[current]

    def flag(code):
        return f'<span class="langs__flag" aria-hidden="true">{FLAGS[code]}</span>'

    links = []
    for code, info in LANGS.items():
        cur = ' aria-current="page"' if code == current else ""
        href = f'{root}{info["path"]}' or "./"
        links.append(
            f'                        <a class="langs__link" href="{href}" lang="{code}" hreflang="{code}"{cur}>'
            f'{flag(code)}<span class="langs__code">{code.upper()}</span>'
            f'<span class="langs__name">{info["name"]}</span></a>'
        )
    return (
        '                <details class="langs">\n'
        '                    <summary class="langs__toggle">\n'
        f'                        {flag(current)}<span class="langs__code">{current.upper()}</span>\n'
        '                        <svg class="langs__chevron" viewBox="0 0 8 5" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true" focusable="false"><path d="M.8.9 4 4.1 7.2.9"/></svg>\n'
        f'                        <span class="visually-hidden">{html.escape(s["lang_label"])}: {LANGS[current]["name"]}</span>\n'
        '                    </summary>\n'
        f'                    <nav class="langs__menu" aria-label="{html.escape(s["lang_label"])}">\n'
        + "\n".join(links)
        + "\n                    </nav>\n"
        "                </details>"
    )


# Only on the default (English) page: send visitors to /ca/ or /es/ when that is
# what their browser prefers, before anything renders or analytics runs. A choice
# made in the language menu (saved by js/scripts.js) always wins over the browser.
REDIRECT_SCRIPT = """    <script>
        (function () {
            var paths = %(paths)s;
            var lang = null;
            try { lang = localStorage.getItem('lang'); } catch (e) {}
            if (!paths.hasOwnProperty(lang)) {
                lang = null;
                var prefs = navigator.languages || [navigator.language || ''];
                for (var i = 0; i < prefs.length && !lang; i++) {
                    var code = String(prefs[i]).toLowerCase().split('-')[0];
                    if (paths.hasOwnProperty(code)) lang = code;
                }
            }
            if (lang && paths[lang]) {
                location.replace(paths[lang] + location.search + location.hash);
            }
        })();
    </script>
"""


def lang_redirect():
    import json
    paths = {code: info["path"] for code, info in LANGS.items()}
    return REDIRECT_SCRIPT % {"paths": json.dumps(paths)}


def hreflang_links():
    lines = [
        f'    <link rel="alternate" hreflang="{code}" href="{SITE}{info["path"]}" />'
        for code, info in LANGS.items()
    ]
    lines.append(f'    <link rel="alternate" hreflang="x-default" href="{SITE}" />')
    return "\n".join(lines)


def build():
    template = (ROOT / "_i18n" / "template.html").read_text(encoding="utf-8")
    keys = set(re.findall(r"\{\{(\w+)\}\}", template))
    generated = {"lang", "root", "canonical", "hreflang_links", "lang_switch", "lang_redirect"}

    for code, info in LANGS.items():
        strings = STRINGS[code]
        missing = keys - generated - strings.keys()
        if missing:
            raise SystemExit(f"{code}: missing strings {sorted(missing)}")

        root = "../" * info["path"].count("/")
        values = {k: html.escape(v, quote=True) for k, v in strings.items()}
        values.update(
            lang=code,
            root=root,
            canonical=SITE + info["path"],
            hreflang_links=hreflang_links(),
            lang_switch=lang_switch(code, root),
            lang_redirect=lang_redirect() if info["path"] == "" else "",
        )
        page = re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], template)

        out = ROOT / info["path"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(page, encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    build()
