#!/usr/bin/env python3
"""Builds the static VersoHub site.

    python3 build.py        -> writes index.html (Arabic, RTL) and en/index.html (English, LTR)

All copy lives in CONTENT below, so the two languages stay in step and every product fact sits
in one place. The output is plain HTML that GitHub Pages serves as-is; commit it with this file.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://versohub.net"
EMAIL = "support@versohub.net"
YEAR = 2026

# --- icons (inline SVG, stroke style) ---------------------------------------------------------
I = {
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "arrow": '<path d="M5 12h14M13 5l7 7-7 7"/>',
    "back": '<path d="M19 12H5M11 5l-7 7 7 7"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "lock": '<rect x="4" y="10" width="16" height="11" rx="3"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    "shield": '<path d="M12 3 5 6v5c0 4.5 3 8.3 7 10 4-1.7 7-5.5 7-10V6l-7-3Z"/><path d="m9 12 2 2 4-4"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    "lang": '<path d="M4 5h8M8 3v2M6 5c0 4 2.5 7 6 8M10 5c0 4-3 7-6 8"/><path d="m13 21 4-9 4 9M14.5 18h5"/>',
    "phone": '<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M11 18h2"/>',
    "trash": '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
    "nosale": '<circle cx="12" cy="12" r="9"/><path d="m5.6 5.6 12.8 12.8"/>',
    "download": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
}


def svg(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>')


# --- content -----------------------------------------------------------------------------------
# Product facts come from each app's store listing / README and the previous versohub.net page.
# Do not add features, numbers or ratings here that the apps do not have.
PRODUCTS = [
    {
        "id": "masroof", "schema_cat": "FinanceApplication", "page": "masroof/",
        "play": "https://play.google.com/store/apps/details?id=com.moheyapps.masroof",
        "privacy": "https://masroof-notify.abdallahmohey.workers.dev/privacy",
        "ar": {
            "name": "مصروف البيت", "cat": "ميزانية البيت",
            "desc": "مصروف البيت بين الزوج والزوجة: الطلبات والدفعات والسُلف وكشف «دفعت عنه» في مكان واحد.",
            "points": ["طلب الشهر بيتكرر كل شهر، وبيتبعت بضغطة واحدة",
                       "السداد كامل أو جزئي، بإنستاباي أو تحويل أو كاش، مع صورة التحويل",
                       "إشعار فوري عند كل طلب أو سداد أو تعديل"],
        },
        "en": {
            "name": "Masroof", "cat": "Household Budget Manager",
            "desc": "Track expenses, manage household budgets and stay in control of your money.",
            "points": ["A monthly list that repeats itself and is sent with one tap",
                       "Settle in full or in part by InstaPay, bank transfer or cash, with a photo of the transfer",
                       "An instant notification for every request, payment or edit"],
        },
    },
    {
        "id": "sirr", "schema_cat": "SecurityApplication", "page": "sirr/",
        "play": "https://play.google.com/store/apps/details?id=com.moheyapps.sirr",
        "privacy": "https://gist.github.com/AbdallahMoheye/eae216d3cbd990fd956d2783ea7c8fcb",
        "ar": {
            "name": "سر", "cat": "مدير باسوردات وخزنة آمنة",
            "desc": "مكان آمن تحفظ فيه باسورداتك وأسرارك الرقمية وتديرها، متشفّر بالكامل على موبايلك.",
            "points": ["تشفير <span class=\"ltr\">AES-256</span> بمفتاح من الباسورد الرئيسي (<span class=\"ltr\">Argon2id</span>)، من غير سيرفرات ولا إعلانات ولا تتبّع",
                       "ملء تلقائي في التطبيقات والمواقع، وفتح بالبصمة، وأكواد التحقق بخطوتين (2FA) جوه التطبيق",
                       "فحص أمان للباسوردات الضعيفة والمكررة والقديمة والمسرّبة، ومولّد باسوردات"],
        },
        "en": {
            "name": "Sirr", "cat": "Password Manager & Secure Vault",
            "desc": "Keep your passwords and digital secrets organized and secure.",
            "points": ["AES-256 encryption with a key derived from your master password (Argon2id); no servers, no ads, no tracking",
                       "Autofill in apps and websites, fingerprint unlock, and built-in two-factor (2FA) codes",
                       "A security check-up for weak, reused, old and leaked passwords, plus a password generator"],
        },
    },
    {
        "id": "ishtirakati", "schema_cat": "FinanceApplication", "page": "ishtirakati/",
        "play": "https://play.google.com/store/apps/details?id=com.moheyapps.ishtirakati",
        "privacy": "https://curadex.app/ishtirakati/privacy.html",
        "ar": {
            "name": "اشتراكاتي", "cat": "الاشتراكات والجمعيات",
            "desc": "كل اشتراكاتك والجمعيات ومواعيد دفعها، مع تذكير قبل كل قسط.",
            "points": ["أي اشتراك أو مبلغ ثابت: شهري أو سنوي أو أسبوعي أو لمدة تحددها، بالجنيه أو الدولار أو اليورو بسعرك",
                       "الجمعيات: القسط وعدد الأسامي ودورك في القبض، واسم كامل أو نص أو ربع",
                       "تذكير قبل كل قسط أو تجديد، وقفل بالبصمة"],
        },
        "en": {
            "name": "Ishtirakati", "cat": "Subscriptions & Savings Groups",
            "desc": "Manage recurring subscriptions and organize group savings.",
            "points": ["Any subscription or fixed payment: monthly, yearly, weekly or a period you set, in EGP, USD or EUR at your own rate",
                       "Savings groups (gam‘eya): instalment, number of shares, start date and your payout turn",
                       "A reminder before every instalment or renewal, and fingerprint lock"],
        },
    },
    {
        "id": "curadex", "schema_cat": "HealthApplication", "page": "curadex/",
        "site": "https://curadex.app",
        "privacy": "https://curadex.app/privacy.html",
        "ar": {
            "name": "Curadex: ملفك الطبي", "cat": "الملف الطبي للعيلة", "pill": "قريباً",
            "desc": "تحاليلك وأشعتك وأدويتك لكل أفراد العيلة، مع قراءة ذكية للنتايج.",
            "points": ["صوّر التحليل، والذكاء الاصطناعي يقارن القيم بالمعدلات الطبيعية",
                       "ملف لكل تخصص، وملف طبي لكل فرد في العيلة",
                       "شارك ملفك مع الطبيب: شاشة عرض، أو PDF، أو رابط تقدر توقفه"],
        },
        "en": {
            "name": "Curadex", "cat": "Family Medical Records & Lab Results", "pill": "Coming soon",
            "desc": "Organize family medical records and test results in one place.",
            "points": ["Photograph a lab result and AI compares each value with its normal range",
                       "A file for each specialty, and a medical profile for each family member",
                       "Share with your doctor: a show-the-doctor screen, a PDF, or a link you can turn off"],
        },
    },
]

T = {
    "ar": {
        "dir": "rtl", "path": "/", "other": "en", "other_path": "/en/", "other_label": "English", "other_short": "EN",
        "title": "VersoHub: تكنولوجيا بتخلّي حياتك أبسط",
        "desc": "VersoHub استوديو مستقل بيعمل تطبيقات بتحل مشاكل حقيقية وبتحترم خصوصيتك: مصروف البيت، سر لإدارة الباسوردات، اشتراكاتي، وCuradex.",
        "og_locale": "ar_EG", "skip": "تخطي للمحتوى",
        "nav": [("#products", "التطبيقات"), ("#privacy", "الخصوصية"), ("#about", "عن VersoHub"), ("#contact", "تواصل")],
        "menu": "القائمة",
        "eyebrow": "استوديو منتجات رقمية مستقل",
        "h1": 'تكنولوجيا <span class="grad">بتخلّي حياتك أبسط.</span>',
        "lead": "بنعمل منتجات رقمية مدروسة بتحل مشاكل حقيقية وبتحترم خصوصيتك.",
        "cta1": "شوف تطبيقاتنا", "cta2": "تواصل معانا",
        "notes": ["بالعربي أولاً", "بياناتك مش للبيع", "أندرويد على Google Play"],
        "pillars_kicker": "طريقتنا",
        "pillars": [("spark", "بسيط عن قصد", "كل تطبيق بيعمل حاجة واحدة كويس، من غير زحمة ولا خطوات ملهاش لازمة."),
                    ("lang", "بالعربي أولاً", "مصممين للحياة اليومية عندنا: الجمعيات، مصروف البيت، وإنستاباي."),
                    ("shield", "خصوصيتك الأساس", "بياناتك بتاعتك. مش بنبيعها لحد، وتقدر تحذفها في أي وقت.")],
        "prod_kicker": "التطبيقات", "prod_h": "أربع تطبيقات، كل واحد بيحل مشكلة",
        "prod_p": "من حساب البيت لحد ملفك الطبي، كل تطبيق معمول عشان يوفّر وقتك ويريّح دماغك.",
        "gp_small": "نزّله من", "details_link": "التفاصيل", "privacy_link": "سياسة الخصوصية", "site_link": "الموقع",
        "spot_kicker": "نظرة من جوه", "spot_h": "Curadex: ملفك الطبي وملف عيلتك في مكان واحد",
        "spot_p": "احفظ التحاليل والأشعات والروشتات، ونظّمها حسب التخصص، واعرضها على طبيبك في ثواني.",
        "spot_points": ["قراءة التحاليل بالذكاء الاصطناعي بلغة سهلة",
                        "متابعة الضغط والسكر بنظرة واحدة",
                        "شاشة «العرض على الطبيب» بخط كبير وواضح"],
        "spot_cta": "اعرف أكتر على curadex.app", "shot_alt": "صورة من تطبيق Curadex",
        "priv_kicker": "الخصوصية", "priv_h": "خصوصيتك مش ميزة إضافية",
        "priv_p": "بنبني كل تطبيق على فكرة واحدة: بياناتك بتاعتك إنت.",
        "priv": [("nosale", "مش بنبيع بياناتك", "بياناتك بتفضل بتاعتك، ومش بنبيعها لأي حد."),
                 ("lock", "التشفير على موبايلك", "سر بيشفّر كل حاجة على موبايلك قبل أي نسخة احتياطية، والباسورد الرئيسي مش بيتحفظ في أي مكان."),
                 ("phone", "على جهازك لما ينفع", "تذكيرات اشتراكاتي بتشتغل على الموبايل نفسه، من غير سيرفر."),
                 ("trash", "تحذف حسابك وقت ما تحب", "من جوه أي تطبيق: الإعدادات ← حذف حسابي، أو ابعتلنا وإحنا نحذفه.")],
        "priv_policies": "سياسات الخصوصية:",
        "about_kicker": "عن VersoHub",
        "about_big": "VersoHub استوديو صغير ومستقل بيعمل تطبيقات <em>للحياة اليومية</em>: البيت، والفلوس، والأمان، والصحة.",
        "about_body": ["بنبدأ من مشكلة حقيقية بنقابلها كل يوم، ونعمل لها أبسط حل ممكن. مفيش مميزات للاستعراض، ومفيش بيانات بتتجمع من غير سبب.",
                       "تطبيقاتنا متاحة على أندرويد، ومكتوبة بالعربي من الأول، ومعظمها بالإنجليزي كمان."],
        "facts": [("٤ تطبيقات", "مصروف البيت، سر، اشتراكاتي، Curadex"), ("أندرويد", "على Google Play"), ("عربي وإنجليزي", "واجهات باللغتين")],
        "contact_h": "تواصل معانا", "contact_p": "أي سؤال أو مشكلة أو اقتراح، ابعتلنا وهنرد عليك.",
        "contact_note": "لحذف حسابك وبياناتك من أي تطبيق: من جوه التطبيق ← الإعدادات ← حذف حسابي، أو ابعتلنا من نفس الإيميل المسجّل بيه وهنحذفها لك.",
        "f_tag": "تكنولوجيا بتخلّي حياتك أبسط.",
        "f_products": "التطبيقات", "f_privacy": "الخصوصية", "f_company": "VersoHub",
        "f_rights": f"© {YEAR} VersoHub · فيرسو هب", "f_made": "تطبيقات بتحترم خصوصيتك.",
    },
    "en": {
        "dir": "ltr", "path": "/en/", "other": "ar", "other_path": "/", "other_label": "العربية", "other_short": "ع",
        "title": "VersoHub: Technology that makes everyday life simpler",
        "desc": "VersoHub is an independent studio building thoughtful apps that respect your privacy: Masroof (household budget manager), Sirr (password manager & secure vault), Ishtirakati (subscriptions & savings groups) and Curadex (family medical records).",
        "og_locale": "en_US", "skip": "Skip to content",
        "nav": [("#products", "Products"), ("#privacy", "Privacy"), ("#about", "About"), ("#contact", "Contact")],
        "menu": "Menu",
        "eyebrow": "Independent digital product studio",
        "h1": 'Technology that makes <span class="grad">everyday life simpler.</span>',
        "lead": "We build thoughtful digital products that solve real problems and respect your privacy.",
        "cta1": "Explore our apps", "cta2": "Get in touch",
        "notes": ["Arabic first", "Your data is not for sale", "Android, on Google Play"],
        "pillars_kicker": "How we work",
        "pillars": [("spark", "Simple on purpose", "Each app does one job well, without clutter or needless steps."),
                    ("lang", "Arabic first", "Designed for everyday life in Egypt and the Arab world: savings groups, household budgets, InstaPay."),
                    ("shield", "Privacy at the core", "Your data is yours. We don’t sell it, and you can delete it at any time.")],
        "prod_kicker": "Products", "prod_h": "Four apps, each solving a real problem",
        "prod_p": "From the household budget to your family’s medical file, every app is made to save you time and worry.",
        "gp_small": "Get it on", "details_link": "Details", "privacy_link": "Privacy policy", "site_link": "Website",
        "spot_kicker": "A closer look", "spot_h": "Curadex: your family’s medical file, in one place",
        "spot_p": "Keep lab results, scans and prescriptions, organise them by specialty, and show them to your doctor in seconds.",
        "spot_points": ["AI reading of lab results, in plain language",
                        "Blood pressure and sugar at a glance",
                        "A large, clear “show the doctor” screen"],
        "spot_cta": "Learn more at curadex.app", "shot_alt": "Screenshot of the Curadex app",
        "priv_kicker": "Privacy", "priv_h": "Privacy is not an add-on",
        "priv_p": "Every app starts from one idea: your data belongs to you.",
        "priv": [("nosale", "We don’t sell your data", "Your data stays yours, and we don’t sell it to anyone."),
                 ("lock", "Encrypted on your phone", "Sirr encrypts everything on your phone before any backup, and your master password is never stored anywhere."),
                 ("phone", "On your device where possible", "Ishtirakati’s reminders run on the phone itself, with no server."),
                 ("trash", "Delete your account any time", "In any app: Settings → Delete my account, or email us and we will delete it.")],
        "priv_policies": "Privacy policies:",
        "about_kicker": "About VersoHub",
        "about_big": "VersoHub is a small, independent studio making apps for <em>everyday life</em>: home, money, security and health.",
        "about_body": ["We start from a real problem we meet every day and build the simplest solution we can. No features for show, and no data collected without a reason.",
                       "Our apps are on Android, written in Arabic from day one, and most are in English too."],
        "facts": [("4 apps", "Masroof, Sirr, Ishtirakati, Curadex"), ("Android", "On Google Play"), ("Arabic & English", "Bilingual interfaces")],
        "contact_h": "Get in touch", "contact_p": "Questions, problems or ideas: write to us and we will reply.",
        "contact_note": "To delete your account and data from any app: in the app, Settings → Delete my account, or email us from the address you signed up with and we will delete it for you.",
        "f_tag": "Technology that makes everyday life simpler.",
        "f_products": "Products", "f_privacy": "Privacy", "f_company": "VersoHub",
        "f_rights": f"© {YEAR} VersoHub", "f_made": "Apps that respect your privacy.",
    },
}


def product_card(p, lang, t):
    c = p[lang]
    pts = "".join(f"<li>{svg('check')}<span>{x}</span></li>" for x in c["points"])
    pill = f'<span class="pill">{escape(c["pill"])}</span>' if c.get("pill") else ""
    acts = []
    if p.get("play"):
        acts.append(f'<a class="gp" href="{p["play"]}" rel="noopener" target="_blank" '
                    f'aria-label="{t["gp_small"]} Google Play: {escape(c["name"])}">{svg("download")}'
                    f'<span><small>{t["gp_small"]}</small>Google Play</span></a>')
    if p.get("site"):
        acts.append(f'<a class="btn btn-ghost btn-sm" href="{p["site"]}" rel="noopener" target="_blank">'
                    f'<span class="ltr">curadex.app</span>{svg("arrow", "flip")}</a>')
    if p.get("page"):
        acts.append(f'<a class="btn btn-ghost btn-sm" href="{p["page"]}">{t["details_link"]}{svg("arrow", "flip")}</a>')
    acts.append(f'<a class="text-link" href="{p["privacy"]}" rel="noopener" target="_blank">{t["privacy_link"]}</a>')
    return f'''
      <article class="product reveal" data-app="{p["id"]}" id="{p["id"]}">
        <div class="p-top">
          <img src="{{a}}img/{p["id"]}-256.webp" width="64" height="64" alt="" loading="lazy" decoding="async">
          {(f'<div><span class="p-brand">{escape(c["name"])}</span><h3 class="p-head">{escape(c["cat"])}</h3></div>') if lang == "en" else (f'<div><h3>{escape(c["name"])}</h3><div class="p-cat">{escape(c["cat"])}</div></div>')}
          {pill}
        </div>
        <p class="p-desc">{escape(c["desc"])}</p>
        <ul class="p-list">{pts}</ul>
        <div class="p-actions">{"".join(acts)}</div>
      </article>'''


def page(lang):
    t = T[lang]
    a = "assets/" if lang == "ar" else "../assets/"
    url = SITE + t["path"]
    names = {p["id"]: p[lang]["name"] for p in PRODUCTS}

    nav = "".join(f'<a href="{h}">{escape(x)}</a>' for h, x in t["nav"])
    notes = "".join(f"<span>{svg('check')}{escape(x)}</span>" for x in t["notes"])
    pillars = "".join(f'<div class="pillar"><div class="ic">{svg(i)}</div><h3>{escape(h)}</h3><p>{escape(x)}</p></div>'
                      for i, h, x in t["pillars"])
    cards = "".join(product_card(p, lang, t) for p in PRODUCTS).replace("{a}", a)
    shots = "".join(f'<figure><img src="{a}img/curadex-{lang}-{i}.webp" width="540" height="960" '
                    f'alt="{t["shot_alt"]} ({i})" loading="lazy" decoding="async"></figure>' for i in (1, 2, 3, 4, 5))
    spot_pts = "".join(f"<li>{svg('check')}<span>{escape(x)}</span></li>" for x in t["spot_points"])
    priv = "".join(f'<div class="p-card reveal"><div class="ic">{svg(i)}</div><h3>{escape(h)}</h3><p>{escape(x)}</p></div>'
                   for i, h, x in t["priv"])
    policies = "".join(f'<a href="{p["privacy"]}" rel="noopener" target="_blank">{escape(names[p["id"]])}</a>' for p in PRODUCTS)
    about_body = "".join(f"<p>{escape(x)}</p>" for x in t["about_body"])
    facts = "".join(f'<div class="fact"><b>{escape(h)}</b><span>{escape(x)}</span></div>' for h, x in t["facts"])
    f_products = "".join(f'<li><a href="#{p["id"]}">{escape(names[p["id"]])}</a></li>' for p in PRODUCTS)
    f_privacy = "".join(f'<li><a href="{p["privacy"]}" rel="noopener" target="_blank">{escape(names[p["id"]])}</a></li>' for p in PRODUCTS)
    f_company = (f'<li><a href="#about">{escape(t["nav"][2][1])}</a></li>'
                 f'<li><a href="mailto:{EMAIL}" class="ltr">{EMAIL}</a></li>'
                 f'<li><a href="{t["other_path"]}" hreflang="{t["other"]}" lang="{t["other"]}">{t["other_label"]}</a></li>')
    org = {"@type": "Organization", "@id": SITE + "/#org", "name": "VersoHub", "alternateName": "فيرسو هب",
           "url": SITE + "/", "logo": SITE + "/assets/img/mark.svg", "email": EMAIL, "sameAs": ["https://curadex.app"]}
    apps = []
    for p in PRODUCTS:
        c = p[lang]
        app = {"@type": "MobileApplication", "name": c["name"], "applicationCategory": p["schema_cat"],
               "operatingSystem": "Android", "description": c["desc"], "publisher": {"@id": SITE + "/#org"},
               "url": p.get("play") or p.get("site")}
        if c.get("cat"):
            app["alternativeHeadline"] = c["cat"]
        apps.append(app)
    ld = json.dumps({"@context": "https://schema.org", "@graph": [org] + apps}, ensure_ascii=False, separators=(",", ":"))

    main = f'''<main id="main">
  <section class="hero">
    <div class="wrap hero-grid">
      <div>
        <span class="eyebrow"><span class="dot"></span>{escape(t["eyebrow"])}</span>
        <h1>{t["h1"]}</h1>
        <p class="lead">{escape(t["lead"])}</p>
        <div class="hero-cta">
          <a class="btn btn-primary" href="#products">{escape(t["cta1"])}{svg("arrow", "flip")}</a>
          <a class="btn btn-ghost" href="#contact">{svg("mail")}{escape(t["cta2"])}</a>
        </div>
        <div class="hero-note">{notes}</div>
      </div>
      <div class="stage" aria-hidden="true">
        <div class="ring"></div><div class="ring r2"></div>
        <div class="tile t1"><img src="{a}img/masroof-256.webp" width="256" height="256" alt=""></div>
        <div class="tile t2"><img src="{a}img/sirr-256.webp" width="256" height="256" alt=""></div>
        <div class="tile t3"><img src="{a}img/ishtirakati-256.webp" width="256" height="256" alt=""></div>
        <div class="tile t4"><img src="{a}img/curadex-256.webp" width="256" height="256" alt=""></div>
        <div class="core"><img src="{a}img/mark.svg" width="64" height="64" alt=""></div>
      </div>
    </div>
  </section>

  <div class="wrap reveal"><h2 class="kicker">{escape(t["pillars_kicker"])}</h2><div class="pillars">{pillars}</div></div>

  <section id="products">
    <div class="wrap">
      <div class="section-head reveal"><span class="kicker">{escape(t["prod_kicker"])}</span><h2>{escape(t["prod_h"])}</h2><p>{escape(t["prod_p"])}</p></div>
      <div class="products">{cards}
      </div>
    </div>
  </section>

  <section class="spot-wrap" aria-labelledby="spot-h">
    <div class="wrap">
      <div class="spotlight reveal">
        <div>
          <span class="kicker">{escape(t["spot_kicker"])}</span>
          <h2 id="spot-h">{escape(t["spot_h"])}</h2>
          <p>{escape(t["spot_p"])}</p>
          <ul class="p-list">{spot_pts}</ul>
          <div class="hero-cta"><a class="btn btn-ghost" href="https://curadex.app" rel="noopener" target="_blank">{escape(t["spot_cta"])}{svg("arrow", "flip")}</a></div>
        </div>
        <section class="shots" tabindex="0" aria-label="{escape(t["shot_alt"])}">{shots}</section>
      </div>
    </div>
  </section>

  <section id="privacy">
    <div class="wrap">
      <div class="section-head reveal"><span class="kicker">{escape(t["priv_kicker"])}</span><h2>{escape(t["priv_h"])}</h2><p>{escape(t["priv_p"])}</p></div>
      <div class="privacy-grid">{priv}</div>
      <div class="policies reveal"><span>{escape(t["priv_policies"])}</span>{policies}</div>
    </div>
  </section>

  <div class="wrap"><div class="divider"></div></div>

  <section id="about">
    <div class="wrap about">
      <div class="reveal"><span class="kicker">{escape(t["about_kicker"])}</span><p class="big">{t["about_big"]}</p></div>
      <div class="body reveal">{about_body}<div class="facts">{facts}</div></div>
    </div>
  </section>

  <section id="contact">
    <div class="wrap">
      <div class="contact reveal">
        <h2>{escape(t["contact_h"])}</h2>
        <p>{escape(t["contact_p"])}</p>
        <a class="btn btn-primary mail" href="mailto:{EMAIL}">{svg("mail")}<span class="ltr">{EMAIL}</span></a>
        <p class="note">{escape(t["contact_note"])}</p>
      </div>
    </div>
  </section>
</main>'''
    return chrome(lang, a, t['path'], t['title'], t['desc'], url, SITE + '/', SITE + '/en/', ld, main, t['other_path'], '')


def chrome(lang, a, home, title, desc, url, alt_ar, alt_en, ld, main, other_path, anchor_base):
    """Head, nav and footer shared by every page. anchor_base is '' on the home page and the
    home path on sub-pages, so nav links like #products still reach the home sections."""
    t = T[lang]
    names = {p["id"]: p[lang]["name"] for p in PRODUCTS}
    nav = "".join(f'<a href="{anchor_base}{h}">{escape(x)}</a>' for h, x in t["nav"])
    def prod_link(p):
        return home + p["page"] if p.get("page") else f'{anchor_base}#{p["id"]}'
    f_products = "".join(f'<li><a href="{prod_link(p)}">{escape(names[p["id"]])}</a></li>' for p in PRODUCTS)
    f_privacy = "".join(f'<li><a href="{p["privacy"]}" rel="noopener" target="_blank">{escape(names[p["id"]])}</a></li>' for p in PRODUCTS)
    f_company = (f'<li><a href="{anchor_base}#about">{escape(t["nav"][2][1])}</a></li>'
                 f'<li><a href="mailto:{EMAIL}" class="ltr">{EMAIL}</a></li>'
                 f'<li><a href="{other_path}" hreflang="{t["other"]}" lang="{t["other"]}">{t["other_label"]}</a></li>')
    font = "ibm-plex-sans-arabic-arabic-700-normal.woff2" if lang == "ar" else "inter-latin-wght-normal.woff2"
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{t["dir"]}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ar" href="{alt_ar}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="x-default" href="{alt_ar}">
<meta name="theme-color" content="#070b0a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="VersoHub">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{t["og_locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{a}img/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{a}img/apple-touch-icon.png">
<link rel="preload" href="{a}fonts/{font}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a}site.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<div class="aura" aria-hidden="true"></div><div class="grid-lines" aria-hidden="true"></div>

<header class="nav" id="top">
  <div class="wrap nav-inner">
    <a class="brand" href="{home}" aria-label="VersoHub"><img src="{a}img/mark.svg" width="30" height="30" alt=""><span>Verso<b>Hub</b></span></a>
    <nav class="nav-links" id="nav-links" aria-label="{t["menu"]}">{nav}</nav>
    <div class="nav-actions">
      <a class="lang" href="{other_path}" hreflang="{t["other"]}" lang="{t["other"]}" aria-label="{t["other_label"]}">{svg("globe")}<span class="label">{t["other_label"]}</span><span class="label-short" aria-hidden="true">{t["other_short"]}</span></a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="{t["menu"]}">{svg("menu")}</button>
    </div>
  </div>
</header>

{main}

<footer>
  <div class="wrap">
    <div class="f-grid">
      <div><a class="brand" href="{home}"><img src="{a}img/mark.svg" width="30" height="30" alt=""><span>Verso<b>Hub</b></span></a><p>{escape(t["f_tag"])}</p></div>
      <div><h2 class="f-h">{escape(t["f_products"])}</h2><ul>{f_products}</ul></div>
      <div><h2 class="f-h">{escape(t["f_privacy"])}</h2><ul>{f_privacy}</ul></div>
      <div><h2 class="f-h">{escape(t["f_company"])}</h2><ul>{f_company}</ul></div>
    </div>
    <div class="f-bottom"><span>{escape(t["f_rights"])}</span><span>{escape(t["f_made"])}</span></div>
  </div>
</footer>

<script src="{a}site.js" defer></script>
</body>
</html>
'''


# --- Product pages ---------------------------------------------------------------------------
# Every feature line comes from the app's Google Play listing (Masroof, Sirr, Ishtirakati: live
# listings checked 15 Dec 2026; Curadex: curadex/store/listing.md, the listing prepared for Play).
# Do not add features, numbers, ratings or reviews that are not there.
L = lambda x: f'<span class="ltr">{x}</span>'
PAGES = {
    "masroof": {"tint": "46, 230, 176",
        "ar": {"lead": "مصروف البيت بيرتّب الحساب بين الزوج والزوجة ببساطة: الطلبات والمصروفات والسداد في مكان واحد.",
               "groups": [
                   ("doc", "طلب الشهر والمصروفات", [
                       "طلب الشهر: قائمة احتياجات البيت بتتكرر كل شهر. الزوجة تعدّل المبالغ وتضيف اللي محتاجاه، وتبعتها بضغطة.",
                       "بيان المصروفات: اللي دفعته الزوجة من فلوسها بيتسجل بنود ويوصل للزوج عشان يسدده.",
                       "طلب إضافي في نص الشهر، وطلب سلفة بتتخصم أوتوماتيك من الشهر الجديد."]),
                   ("check", "السداد والتعديل", [
                       "السداد كامل أو جزئي، بإنستاباي أو تحويل بنكي أو كاش، مع صورة التحويل.",
                       "الزوج يقدر يعدّل المبالغ، والتعديل بيظهر عند الاتنين."]),
                   ("spark", "متابعة من غير مجهود", [
                       "كل الشهور محفوظة: الشهر ده واللي قبله وأرشيف كامل.",
                       "إشعارات فورية لما يوصل طلب أو سداد أو تعديل.",
                       "كل بند بأيقونة معبّرة، والربط بين الموبايلين بكود بيت من 6 أرقام."]),
                   ("shield", "خصوصيتك", ["من غير إعلانات ولا تتبّع."]),
               ]},
        "en": {"lead": "Masroof keeps the household budget between husband and wife simple: monthly requests, expenses and settlement in one place.",
               "groups": [
                   ("doc", "Monthly list and expenses", [
                       "Monthly request: a list of household needs that repeats every month. The wife adjusts the amounts, adds what is needed and sends it with one tap.",
                       "Expense statement: what the wife paid from her own money is logged item by item and sent to the husband to settle.",
                       "An extra request mid-month, and an advance that is deducted automatically from the next month."]),
                   ("check", "Settling and editing", [
                       "Settle in full or in part by InstaPay, bank transfer or cash, with a photo of the transfer.",
                       "The husband can edit amounts, and the change shows on both phones."]),
                   ("spark", "Effortless tracking", [
                       "Every month is kept: this month, last month and a full archive.",
                       "Instant notifications when a request, payment or edit arrives.",
                       "Each item has its own icon, and the two phones link with a 6-digit household code."]),
                   ("shield", "Your privacy", ["No ads and no tracking."]),
               ],
               "note": "Masroof is in Arabic."}},
    "sirr": {"tint": "139, 108, 255",
        "ar": {"lead": "مكان آمن تحفظ فيه باسورداتك وأسرارك الرقمية وتديرها، متشفّر بتشفير إنت بس اللي تقدر تفتحه.",
               "groups": [
                   ("lock", "خصوصي من الأساس", [
                       f"الخزنة بتتشفّر على موبايلك بـ {L('AES-256')} وبمفتاح جاي من الباسورد الرئيسي ({L('Argon2id')}).",
                       "من غير سيرفرات، ولا حسابات عندنا، ولا إعلانات، ولا تتبّع. إحنا عمرنا ما بنشوف باسورداتك.",
                       "تصوير الشاشة مقفول من الأول."]),
                   ("spark", "سريع كل يوم", [
                       "افتح ببصمتك.",
                       "ملء تلقائي لأسماء المستخدمين والباسوردات في التطبيقات والمواقع.",
                       "أكواد التحقق بخطوتين (2FA) جوه التطبيق: امسح الـ QR مرة، وانسخ الكود بلمسة.",
                       "نسخ آمن: الباسورد المنسوخ مش بيظهر في معاينة الحافظة، وبيتمسح بعد 30 ثانية."]),
                   ("doc", "متنظّم بطريقتك", [
                       "فولدرات للبنوك والمحافظ والمواقع والتطبيقات والإيميل وغيرها، وفولدراتك إنت.",
                       "اختيار البنك أو المحفظة، مع دعم حسابات الشركات ولينك الدخول ورقم الشركة.",
                       "المفضلة والبحث والفلاتر."]),
                   ("shield", "فحص أمان", [
                       "درجة أمان وخطة واضحة ترفعها.",
                       f"بيلاقي الباسوردات الضعيفة والمكررة والقديمة والمسرّبة. فحص التسريب عن طريق {L('Have I Been Pwned')}، وبيتبعت 5 حروف بس من الـ hash.",
                       "مولّد باسوردات: عشوائية أو جُمل سهلة تفتكرها.",
                       "بيحتفظ بباسورداتك القديمة لو احتجتها."]),
                   ("download", "تنقل بسهولة", [
                       "استيراد من Google Password Manager وChrome وSamsung وFirefox وBitwarden (ملف CSV)، مع اكتشاف المكرر.",
                       "نسخة احتياطية متشفّرة أوتوماتيك على Google Drive بتاعك، واسترجاعها على موبايل جديد.",
                       "إضافة لـ Chrome تملا بيانات الدخول على الكمبيوتر."]),
               ],
               "plans": ("مجاني وPro", "عربي وإنجليزي. مجاني لحد 30 حساب، وسر Pro بيفتح حسابات من غير حدود، والنسخة الاحتياطية على Drive، وإضافة Chrome، وفحص التسريب الكامل.")},
        "en": {"lead": "A secure place to store and manage your passwords and digital secrets, protected by encryption only you can open.",
               "groups": [
                   ("lock", "Private by design", [
                       "Your vault is encrypted on your phone with AES-256 and a key derived from your master password (Argon2id).",
                       "No servers, no accounts with us, no ads, no tracking. We never see your passwords.",
                       "Screenshots are blocked by default."]),
                   ("spark", "Fast every day", [
                       "Unlock with your fingerprint.",
                       "Autofill usernames and passwords in apps and websites.",
                       "Built-in two-factor (2FA) codes: scan the QR code once and copy the 6-digit code in a tap.",
                       "Copy safely: copied passwords are hidden from the clipboard preview and cleared after 30 seconds."]),
                   ("doc", "Organised the way you think", [
                       "Folders for banks, wallets, websites, apps, email and more, plus your own.",
                       "Bank and wallet picker with corporate (business) banking support, login link and Company ID.",
                       "Favorites, search and filters."]),
                   ("shield", "A security check-up", [
                       "Security score with a clear plan to raise it.",
                       "Finds weak, reused, old and leaked passwords (leak check via Have I Been Pwned; only 5 hash characters are sent).",
                       "Password generator: random or easy-to-remember phrases.",
                       "Keeps your previous passwords in case you need them."]),
                   ("download", "Move in easily", [
                       "Import from Google Password Manager, Chrome, Samsung, Firefox or Bitwarden (CSV), with duplicate detection.",
                       "Automatic encrypted backup to your own Google Drive, and restore on a new phone.",
                       "Companion Chrome extension to fill your logins on your computer."]),
               ],
               "plans": ("Free and Pro", "Arabic and English. Free for up to 30 accounts; Sirr Pro unlocks unlimited accounts, Drive backup, the Chrome extension and full leak checks.")}},
    "ishtirakati": {"tint": "255, 200, 87",
        "ar": {"lead": "اشتراكاتي بيجمع كل التزاماتك في مكان واحد: الاشتراكات الشهرية والسنوية، وأي مبلغ ثابت بتدفعه، والجمعيات على الطريقة المصرية.",
               "groups": [
                   ("doc", "ملخص الشهر من غير زحمة", [
                       "المستحق والمدفوع والباقي لكل شهر.",
                       "الدفعة الجاية متحددة.",
                       "تذكير قبل كل قسط أو تجديد."]),
                   ("spark", "الاشتراكات والالتزامات", [
                       "أي اشتراك أو مصروف ثابت: شهري أو سنوي أو أسبوعي أو لمدة تحددها.",
                       "تقدر تضيف اشتراك بتاريخ قديم وتعلّم على اللي اتدفع.",
                       "بالجنيه أو الدولار أو اليورو، بسعر الصرف بتاعك."]),
                   ("check", "الجمعيات", [
                       "القسط، وعدد الأسامي، وتاريخ البداية، ودورك في القبض.",
                       "اسم كامل أو نص اسم أو ربع اسم، وأكتر من دور.",
                       "حصالة بتتملا مع كل قسط، وعدّ تنازلي لدفعتك الجاية.",
                       "تكلم صاحب الجمعية أو تبعتله إيصال الدفع على واتساب."]),
                   ("lock", "خصوصيتك", [
                       "قفل بالبصمة.",
                       "بياناتك على موبايلك، والمزامنة مع حساب جوجل اختيارية.",
                       "من غير إعلانات."]),
               ],
               "plans": ("مجاني وPro", "النسخة المجانية فيها 5 اشتراكات وجمعية واحدة. Pro بيشيل الحدود، ويفتح وضع صاحب الجمعية، ومعاه 7 أيام مجاناً."),
               "note": "اشتراكاتي للتنظيم والتذكير بس، ومش بيحوّل أو يستلم أي فلوس."},
        "en": {"lead": "Ishtirakati brings all your obligations together in one place: monthly and yearly subscriptions, any fixed amount you pay, and Egyptian-style savings groups (gam‘eya).",
               "groups": [
                   ("doc", "A clear monthly summary", [
                       "Due, paid and remaining for each month.",
                       "Your next payment, scheduled.",
                       "A reminder before every instalment or renewal."]),
                   ("spark", "Subscriptions and obligations", [
                       "Any subscription or fixed expense: monthly, yearly, weekly or for a period you set.",
                       "Add a subscription with a past start date and mark what was paid.",
                       "In Egyptian pounds, US dollars or euros, at your own exchange rate."]),
                   ("check", "Savings groups", [
                       "Instalment, number of shares, start date and your payout turn.",
                       "A full, half or quarter share, and more than one turn.",
                       "A piggy bank that fills with each instalment, and a countdown to your next payment.",
                       "Contact the group organiser or send the payment receipt on WhatsApp."]),
                   ("lock", "Your privacy", [
                       "Fingerprint lock.",
                       "Your data stays on your phone; syncing with your Google account is optional.",
                       "No ads."]),
               ],
               "plans": ("Free and Pro", "The free version includes 5 subscriptions and 1 savings group. Pro removes the limits, unlocks organiser mode and comes with 7 free days."),
               "note": "Ishtirakati is for organising and reminders only; it does not send or receive any money."}},
    "curadex": {"tint": "64, 196, 150", "shots": True,
        "ar": {"lead": "Curadex ملفك الطبي وملف عيلتك في مكان واحد: احفظ التحاليل والأشعات والروشتات، ونظّمها حسب التخصص، واقرا نتايجها بالذكاء الاصطناعي، واعرضها على طبيبك في ثواني.",
               "groups": [
                   ("spark", "قراءة التحاليل بالذكاء الاصطناعي", [
                       "صوّر نتيجة التحليل، وCuradex بيطلّع القيم ويقارنها بالمعدلات الطبيعية ويكتبلك ملخص بسيط.",
                       "بيشرح تقارير الأشعة والتقارير الطبية بلغة سهلة، حتى لو مكتوبة بالإنجليزي أو الفرنساوي."]),
                   ("doc", "ملفات حسب التخصص ولكل العيلة", [
                       "لكل تخصص ملف فيه التحاليل والأشعات والشكاوى ومواعيد الدكتور والأدوية الخاصة بيه، والذكاء الاصطناعي بيقترح الملف المناسب.",
                       "ملف طبي لكل فرد: فصيلة الدم، والطول والوزن ومؤشر كتلة الجسم، والأمراض المزمنة، والحساسية، والأدوية، وجهة اتصال للطوارئ."]),
                   ("check", "المشاركة مع الطبيب", [
                       "شاشة «العرض على الطبيب» بخط كبير وواضح.",
                       "تقرير PDF منظّم يتبعت على واتساب أو الإيميل.",
                       "رابط يفتحه الطبيب من أي جهاز، وتقدر توقفه في أي وقت."]),
                   ("phone", "متابعة وتذكيرات", [
                       "سجّل قراءات الضغط والسكر وتابع تطورها برسوم بيانية.",
                       "تذكير بمواعيد الأدوية والدكتور، وعدّاد لأكواب المية.",
                       "أرقام الإسعاف والشرطة والمطافي حسب دولتك."]),
                   ("lock", "خصوصيتك أولاً", ["بياناتك على موبايلك، ونسختها الاحتياطية على Google Drive بتاعك، مش على سيرفراتنا. من غير إعلانات، ومش بنبيع بياناتك."]),
               ],
               "plans": ("مجاني وPremium", "المجاني فيه فردين و3 قراءات ذكية في الشهر وملفين. Premium: أفراد وملفات من غير حدود، و30 قراءة ذكية في الشهر، وإرسال PDF ورابط للطبيب. تجربة مجانية 7 أيام."),
               "note": "Curadex مش جهاز طبي، ولا بيشخّص أو يعالج أي مرض. نتايج الذكاء الاصطناعي للاسترشاد، فاستشير طبيبك دايماً."},
        "en": {"lead": "Curadex keeps your family's medical file in one place. Store lab results, scans and prescriptions, organise them by specialty, read them with AI, and show them to your doctor in seconds.",
               "groups": [
                   ("spark", "AI lab reading", [
                       "Snap a photo of a lab report and Curadex extracts the values, compares them with normal ranges and writes a simple summary.",
                       "It also explains scan and medical reports in plain language, even when they are in English, French or Arabic."]),
                   ("doc", "Folders by specialty, for the whole family", [
                       "Each specialty gets a folder with its labs, scans, complaints, doctor appointments and medicines; AI suggests the right folder for every file.",
                       "A medical profile for each person: blood type, height, weight and BMI, chronic conditions, allergies, medications and an emergency contact."]),
                   ("check", "Share with your doctor", [
                       "A “show the doctor” screen with large, clear text.",
                       "A tidy PDF report via WhatsApp or email.",
                       "A link your doctor can open on any device; stop it any time."]),
                   ("phone", "Tracking and reminders", [
                       "Log blood pressure and sugar readings and follow trends with charts.",
                       "Medicine and doctor appointment reminders, plus a water cup counter.",
                       "Ambulance, police and fire numbers for your country."]),
                   ("lock", "Privacy first", ["Your data stays on your phone and backs up to your own Google Drive, not our servers. No ads, and we never sell your data."]),
               ],
               "plans": ("Free and Premium", "Free: 2 people, 3 AI readings a month and 2 folders. Premium: unlimited people and folders, 30 AI readings a month, PDF and doctor links. 7-day free trial."),
               "note": "Curadex is not a medical device and does not diagnose, treat, cure or prevent any medical condition. AI results are for guidance only; always consult your doctor."}},
}
PAGE_UI = {
    "ar": {"back": "كل التطبيقات", "privacy": "سياسة الخصوصية", "site": "الموقع", "soon": "قريباً على Google Play", "shots": "صور من التطبيق"},
    "en": {"back": "All apps", "privacy": "Privacy policy", "site": "Website", "soon": "Coming soon to Google Play", "shots": "Screenshots of the app"},
}


def product_page(pid, lang):
    t, ui = T[lang], PAGE_UI[lang]
    p = next(x for x in PRODUCTS if x["id"] == pid)
    c, P = p[lang], PAGES[pid]
    S = P[lang]
    home = t["path"]
    a = "../assets/" if lang == "ar" else "../../assets/"
    url = SITE + home + pid + "/"
    other_path = T[t["other"]]["path"] + pid + "/"
    if lang == "en":
        title = f'{c["name"]}: {c["cat"]} | VersoHub'
        ident = f'<div><span class="pp-brand">{escape(c["name"])}</span><h1>{escape(c["cat"])}</h1></div>'
    else:
        title = f'{c["name"]}: {c["cat"]} | VersoHub'
        ident = f'<div><h1>{escape(c["name"])}</h1><p class="pp-cat">{escape(c["cat"])}</p></div>'
    desc = c["desc"] + " " + S["lead"] if lang == "en" else S["lead"]
    if len(desc) > 300:
        desc = S["lead"]
    groups = "".join(
        f'<div class="p-card reveal"><div class="ic">{svg(i)}</div><h2 class="pc-h">{escape(h)}</h2>'
        f'<ul class="p-list">{"".join(f"<li>{svg("check")}<span>{x}</span></li>" for x in items)}</ul></div>'
        for i, h, items in S["groups"])
    acts = []
    if p.get("play"):
        acts.append(f'<a class="gp" href="{p["play"]}" rel="noopener" target="_blank">{svg("download")}<span><small>{t["gp_small"]} </small>Google Play</span></a>')
    else:
        acts.append(f'<span class="pill pp-soon">{escape(ui["soon"])}</span>')
    if p.get("site"):
        acts.append(f'<a class="btn btn-ghost btn-sm" href="{p["site"]}" rel="noopener" target="_blank"><span class="ltr">curadex.app</span>{svg("arrow", "flip")}</a>')
    acts.append(f'<a class="btn btn-ghost btn-sm" href="{p["privacy"]}" rel="noopener" target="_blank">{escape(ui["privacy"])}</a>')
    shots = ""
    if P.get("shots"):
        shots = ('<section class="pp-shots"><div class="wrap"><div class="shots" tabindex="0" aria-label="' + escape(ui["shots"]) + '">'
                 + "".join(f'<figure><img src="{a}img/curadex-{lang}-{i}.webp" width="540" height="960" alt="{escape(ui["shots"])} ({i})" loading="lazy" decoding="async"></figure>' for i in range(1, 6))
                 + '</div></div></section>')
    plans = f'<div class="plans reveal"><h2>{escape(S["plans"][0])}</h2><p>{escape(S["plans"][1])}</p></div>' if S.get("plans") else ""
    note = f'<p class="pp-note reveal">{escape(S["note"])}</p>' if S.get("note") else ""
    app = {"@context": "https://schema.org", "@type": "MobileApplication", "name": c["name"], "alternativeHeadline": c["cat"],
           "description": c["desc"], "applicationCategory": p["schema_cat"], "operatingSystem": "Android", "url": url,
           "publisher": {"@type": "Organization", "name": "VersoHub", "url": SITE + "/"}}
    if p.get("play"):
        app["installUrl"] = p["play"]
    ld = json.dumps(app, ensure_ascii=False, separators=(",", ":"))
    main = f'''<main id="main" class="product-page" data-app="{pid}">
  <section class="hero">
    <div class="wrap hero-grid">
      <div>
        <a class="eyebrow back" href="{home}#products">{svg("back", "flip")}{escape(ui["back"])}</a>
        <div class="pp-id"><img src="{a}img/{pid}-256.webp" width="72" height="72" alt="">{ident}</div>
        <p class="pp-tag">{escape(c["desc"])}</p>
        <p class="lead">{escape(S["lead"])}</p>
        <div class="hero-cta">{"".join(acts)}</div>
      </div>
      <div class="vault" aria-hidden="true"><div class="vault-ring"></div><div class="vault-ring r2"></div><img src="{a}img/{pid}-256.webp" width="256" height="256" alt=""></div>
    </div>
  </section>
  {shots}
  <section class="pp-features">
    <div class="wrap"><div class="privacy-grid">{groups}</div>{plans}{note}</div>
  </section>
</main>'''
    return chrome(lang, a, home, title, desc, url, SITE + "/" + pid + "/", SITE + "/en/" + pid + "/", ld, main, other_path, home)

if __name__ == "__main__":
    clean = lambda h: "\n".join(l.rstrip() for l in h.split("\n"))
    (ROOT / "index.html").write_text(clean(page("ar")), encoding="utf-8")
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en" / "index.html").write_text(clean(page("en")), encoding="utf-8")
    for pid in PAGES:
        for lang, d in (("ar", ROOT / pid), ("en", ROOT / "en" / pid)):
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(clean(product_page(pid, lang)), encoding="utf-8")
    print("built home pages and product pages for", ", ".join(PAGES))
