# -*- coding: utf-8 -*-
"""The Spanish edition's table of contents: sections, portraits, and where each scan lives.

Each portrait: (slug, short name for the grid, full chapter title, scan file, focus point).
Section names, taglines and chapter titles here are only fallbacks: the real ones come from
the manuscript (tools/es/chapters/_book.json, written by import_manuscript.py).
The focus point says which part of the picture stays visible when the grid crops it
to a uniform tile ("left% top%").
"""

SCANS = "~/Desktop/Dan/fearless scans"

SECTIONS = [
    ("transformadoras", "Transformadoras",
     "La juventud está cambiando el mundo hoy, sin esperar a mañana.", [
        ("kamryn-gardner", "Kamryn Gardner", "Kamryn Gardner", "art.PDF", "50% 35%"),
        ("iris-haq-lukolyo", "Iris Haq-Lukolyo", "Iris Haq-Lukolyo", "iris haq lukolyo.jpg", "40% 40%"),
        ("dasia-taylor", "Dasia Taylor", "Dasia Taylor", "dasia taylor.jpg", "62% 40%"),
        ("greta-thunberg", "Greta Thunberg", "Greta Thunberg", "greta.jpg", "50% 30%"),
    ]),
    ("abrecaminos", "Abrecaminos",
     "Mujeres que abrieron su propio camino en campos donde las rutas tradicionales eran limitadas.", [
        ("mimi-knoop", "Mimi Knoop", "Mimi Knoop", "mimi.jpg", "65% 35%"),
        ("brenda-landau", "Brenda Landau", "Brenda Landau", "brenda.jpg", "60% 35%"),
        ("lozen", "Lozen", "Lozen", "lozen.jpg", "65% 40%"),
        ("robin-andrea-mcbride", "Robin y Andréa McBride", "Robin y Andréa McBride", "mcbride.jpg", "50% 40%"),
        ("fannie-rosenfeld", "Fannie Rosenfeld", "Fannie “Bobbie” Rosenfeld", "fannie.jpg", "50% 30%"),
        ("wasp", "Las pilotos WASP", "Las Pilotos del Servicio Aéreo Femenino (WASP)", "DOC043.PDF", "30% 50%"),
    ]),
    ("pioneras", "Pioneras",
     "Mujeres que rompieron techos de cristal al conquistar puestos que antes les estaban vedados.", [
        ("kamala-harris", "Kamala Harris", "Kamala Harris", "kamala.jpg", "50% 30%"),
        ("michelle-howard", "Michelle Howard", "Almirante Michelle Howard", "michelle howard.jpg", "50% 30%"),
        ("susan-la-flesche-picotte", "Susan La Flesche Picotte", "Dra. Susan La Flesche Picotte", "la fleshe picotte.jpg", "45% 45%"),
        ("kate-mccue", "Kate McCue", "Kate McCue", "kate mccue.jpg", "68% 30%"),
        ("janet-yellen", "Janet Yellen", "Dra. Janet Yellen", "DOC049.png", "42% 58%"),
    ]),
    ("innovadoras", "Innovadoras",
     "Vieron lo que podía ser y lo hicieron realidad.", [
        ("alice-ball", "Alice Ball", "Alice Ball", "alice ball.jpg", "45% 40%"),
        ("margaret-hamilton", "Margaret Hamilton", "Margaret Hamilton", "margaret hamilton.jpg", "38% 50%"),
        ("katalin-kariko", "Katalin Karikó", "Dra. Katalin Karikó", "katalin kariko.jpg", "50% 50%"),
        ("chien-shiung-wu", "Chien-Shiung Wu", "Dra. Chien-Shiung Wu", "chien shiung wu.jpg", "45% 40%"),
    ]),
    ("visionarias", "Visionarias",
     "Transforman nuestra manera de ver el mundo.", [
        ("julia-cameron", "Julia Cameron", "Julia Cameron", "julia cameron.jpg", "45% 40%"),
        ("julia-margaret-cameron", "Julia Margaret Cameron", "Julia Margaret Cameron", "julia margaret cameron.jpg", "50% 45%"),
        ("anne-frank", "Ana Frank", "Ana Frank", "anne frank.jpg", "50% 40%"),
        ("michaela-goade", "Michaela Goade", "Michaela Goade", "art010.jpg", "62% 35%"),
    ]),
    ("defensoras", "Defensoras",
     "Mujeres que alzaron la voz para luchar por otras personas que enfrentaban la injusticia.", [
        ("melissa-blake", "Melissa Blake", "Melissa Blake", "melissa blake.jpg", "50% 50%"),
        ("allyson-felix", "Allyson Felix", "Allyson Felix", "allyson felix.jpg", "50% 30%"),
        ("shaymaa-ismaaeel", "Shaymaa Ismaa’eel", "Shaymaa Ismaa’eel", "shayma.jpg", "50% 30%"),
        ("alexandria-ocasio-cortez", "Alexandria Ocasio-Cortez", "Alexandria “AOC” Ocasio-Cortez", "DOC035.PDF", "42% 45%"),
        ("megan-rapinoe", "Megan Rapinoe", "Megan Rapinoe", "megan rapinoe.jpg", "60% 40%"),
        ("jessica-wade", "Jessica Wade", "Dra. Jessica Wade, BEM", "jessica wade.jpg", "50% 35%"),
    ]),
    ("resistentes", "Resistentes",
     "Lo arriesgaron todo cuando más importaba.", [
        ("corrie-ten-boom", "Corrie ten Boom", "Corrie ten Boom", "corrie ten boom.jpg", "50% 40%"),
        ("reina-ester", "La reina Ester", "La reina Ester", "esther.jpg", "50% 35%"),
        ("behishta-khairuddin", "Behishta Khairuddin", "Behishta Khairuddin", "Behishta.jpg", "38% 44%"),
        ("amanda-nguyen", "Amanda Nguyen", "Amanda Nguyen", "amanda n.jpg", "22% 35%"),
    ]),
    ("reinventoras", "Reinventoras",
     "Demostraron que nunca es tarde para empezar.", [
        ("julia-hawkins", "Julia Hawkins", "Julia Hawkins", "julia hawkins.jpg", "55% 25%"),
        ("maggie-kuhn", "Maggie Kuhn", "Maggie Kuhn", "maggie kuhn.jpg", "50% 30%"),
        ("pat-smith", "Pat Smith", "Pat “Action Nan” Smith", "pat smith.jpg", "50% 15%"),
        ("masako-wakamiya", "Masako Wakamiya", "Masako “Ma-chan” Wakamiya", "masako.jpg", "68% 20%"),
    ]),
]

# Three portraits only exist as raw scanner pages; trim to the artwork.
# (left, top, right, bottom) as fractions of the page.
CROPS = {
    "DOC035.PDF": (0.275, 0.035, 0.983, 0.985),
    "art.PDF": (0.280, 0.037, 0.975, 0.983),
    "DOC043.PDF": (0.268, 0.192, 0.938, 0.765),
}

# Grid thumbnails are square. White paper around each scan is trimmed automatically;
# this is how much of what is left the square shows (1.0 = as much as fits). Smaller = zoomed in.
THUMB_ZOOM_DEFAULT = 0.96
THUMB_ZOOM = {
    "brenda-landau": 0.74,
    "megan-rapinoe": 0.78,
    "janet-yellen": 0.80,
    "behishta-khairuddin": 0.86,
}

# Opening text on the grid page: a cut-down of the back-cover blurb (same wording as the
# manuscript, with sentences removed). Set to None to use the manuscript's full blurb.
HERO_TEXT = [
    "Conoce a la niña de siete años que desafió a una cadena de tiendas multimillonaria con una simple carta escrita a mano, a la científica ganadora del Premio Nobel cuyas investigaciones, rechazadas durante décadas, se convirtieron en una vacuna que salvó vidas, y a la mujer que se arriesgó a ser torturada y ejecutada para sacar en secreto su maestría bajo el régimen talibán.",
    "Son solo tres de las 37 mujeres extraordinarias que este libro celebra. En sus retratos y en sus caminos descubrimos un hilo común: una valentía que va más allá de la época y de las circunstancias. Este libro es una invitación a encontrar esa misma valentía dentro de ti.",
]

# The Spanish title shown on every page. This wins over the title on the first line of the
# manuscript (which still said "Retratos sin miedo" on 10 Dec 2026). Set to None to use the manuscript's.
BOOK_TITLE = "Retratos sin temor"

# ---------------------------------------------------------------------------------------------
# English edition (/en). Same portraits, pictures and layout; only the words differ.
# Its text lives in tools/es/chapters-en/ and it borrows the pictures and stylesheet from /es.

# Names under the thumbnails where the English differs from the Spanish list above.
EN_NAMES = {
    "robin-andrea-mcbride": "Robin & Andréa McBride",
    "wasp": "Women’s Airforce Service Pilots",
    "anne-frank": "Anne Frank",
    "reina-ester": "Queen Esther",
}
# Page addresses where the English differs (the picture files keep the names above).
EN_SLUGS = {"reina-ester": "queen-esther"}

EN_HERO_TEXT = [
    "Meet the seven-year-old who challenged a billion-dollar retailer with just a handwritten letter, the Nobel Prize-winning scientist whose decades of rejected research became a lifesaving vaccine, and the woman who risked torture and execution to secretly earn her master's degree under Taliban rule.",
    "These are just three of the 37 remarkable women celebrated in this book. In their portraits and their journeys, we discover a common thread of fearlessness that transcends time and circumstance. This book is an invitation to find the same courage within yourself.",
]

# Slips in the English Word manuscript, corrected on the way in (left: as typed, right: as shown).
EN_FIXES = [
    ("Kamryn Garder", "Kamryn Gardner"),
    ("Katherine Karikó", "Katalin Karikó"),
    ("Katalin Kariko ", "Katalin Karikó "),
    ("Adm. Michelle Howard, USN, Retired", "Admiral Michelle Howard, USN Retired"),
    ("Fannie “Bobby” Rosenfeld", "Fannie “Bobbie” Rosenfeld"),
    ("First Native American to earn a medical degree", "First Native American woman to earn a medical degree"),
]

# One sentence on what each woman did, written from her chapter. Used in llms.txt and as the
# description search engines show for the English chapter pages. Edit freely.
EN_ABOUT = {
    "kamryn-gardner": "First grader who took on Old Navy over the fake pockets on girls’ jeans, and won the company over.",
    "iris-haq-lukolyo": "Fifth grader who spoke up when her class skipped over slavery, and whose published essay called on schools to teach the full history of America.",
    "dasia-taylor": "Teen inventor of color-changing stitches that reveal an infected wound, a low-cost option for people without access to high-tech medicine.",
    "greta-thunberg": "Swedish activist who, as a teenager, became the voice of a generation demanding that world leaders act on climate change.",
    "mimi-knoop": "Pioneering professional skateboarder who fought for and won equal prize money for women at the X Games.",
    "brenda-landau": "Finance executive who rose from a small mountain town in Guatemala to a career as a respected leader in finance.",
    "lozen": "Apache warrior and medicine woman who fought to defend her people and their homeland from US and Mexican forces.",
    "robin-andrea-mcbride": "Sisters who built McBride Sisters Wine Company into the largest Black-owned wine company in the US.",
    "fannie-rosenfeld": "Canadian Olympic gold medalist and multi-sport star, among the first women to compete in Olympic track and field.",
    "wasp": "The Women’s Airforce Service Pilots, the more than 1,000 women who flew US military aircraft during World War II.",
    "kamala-harris": "First female Vice President of the United States.",
    "michelle-howard": "Highest-ranking female officer in US Navy history, who led the task force that rescued Captain Phillips from Somali pirates, the story behind the Tom Hanks movie Captain Phillips.",
    "susan-la-flesche-picotte": "First Native American woman to earn a medical degree, who devoted her life to caring for the Omaha people and built a hospital on their reservation.",
    "kate-mccue": "First American woman to captain a mega cruise ship.",
    "janet-yellen": "Economist who was the first woman to lead the US Treasury and the Federal Reserve.",
    "alice-ball": "Chemist who developed the first effective treatment for leprosy, the standard of care around the world for decades.",
    "margaret-hamilton": "Computer science pioneer who led the team that wrote the software for the Apollo moon landing, known as the mother of software engineering.",
    "katalin-kariko": "Nobel Prize-winning biochemist whose mRNA research made the COVID-19 vaccines possible.",
    "chien-shiung-wu": "Experimental physicist, known as the “First Lady of Physics,” whose experiment overturned a fundamental law of physics.",
    "julia-cameron": "Author of The Artist’s Way, the bestselling guide that has helped millions of people reclaim their creativity.",
    "julia-margaret-cameron": "Victorian photographer who took up the camera at 48 and became known for her portraits of the leading figures of her era.",
    "anne-frank": "Teenage diarist whose account of hiding from the Nazis has been read around the world.",
    "michaela-goade": "First Native American illustrator to win the Caldecott Medal.",
    "melissa-blake": "Writer and disability activist who turned online abuse about her appearance into a movement for disabled people to be seen.",
    "allyson-felix": "Olympic champion sprinter whose public stand led Nike to protect the pay of pregnant athletes.",
    "shaymaa-ismaaeel": "Woman who answered anti-Muslim protesters with a smile, in a viral photo about meeting hatred with kindness.",
    "alexandria-ocasio-cortez": "US Representative from New York and the youngest woman ever to serve in Congress, who called out misogyny on the House floor.",
    "megan-rapinoe": "World Cup-winning soccer star who led the fight that won equal pay for the US women’s national team.",
    "jessica-wade": "Physicist who has written more than 2,000 Wikipedia articles about overlooked women scientists.",
    "corrie-ten-boom": "Member of the Dutch resistance whose family helped about 800 Jews escape the Nazis, and later an evangelist and author.",
    "reina-ester": "Biblical queen of Persia who risked her life to save the Jewish people from genocide.",
    "behishta-khairuddin": "Student from Afghanistan who defied the Taliban’s ban on women’s education to earn a master’s degree in chemical engineering in secret.",
    "amanda-nguyen": "Civil rights activist who won new legal protections for sexual assault survivors with the Survivors’ Bill of Rights Act.",
    "julia-hawkins": "Centenarian sprinter who set a world record in the 100-meter dash for runners over 100.",
    "maggie-kuhn": "Founder of the Gray Panthers, who fought age discrimination and helped end mandatory retirement in the US.",
    "pat-smith": "Grandmother known as “Action Nan,” whose weekly beach cleanups grew into a campaign that helped bring about the UK’s ban on plastic straws.",
    "masako-wakamiya": "One of the world’s oldest app developers, who taught herself to code in her 80s to build a game for older people.",
}

LANGS = {
    "es": dict(
        hidden=True,    # True = pages tell search engines to stay away
        menu=None,      # no site menu on the Spanish pages
        out="es", chapters="chapters", assets="", other="en", intro="introduccion",
        # Spanish: only the block at the bottom of the grid page, one button (Amazon, sold worldwide),
        # and it says the printed book is in English. No top button, no line on the chapter pages.
        buy=dict(title="Compra el libro", link=None, short=None,
                 text="¿Quieres tener a estas mujeres extraordinarias en tus manos? El libro impreso está disponible en Amazon, en inglés.",
                 buttons=[("Comprar el libro", "https://www.amazon.com/dp/B0GMNX4N43")]),
        title=BOOK_TITLE, subtitle="Mujeres que se atrevieron a transformar el mundo", hero=HERO_TEXT,
        names={}, slugs={}, fixes=[("La primera persona nativa americana en obtener un título de medicina", "La primera mujer nativa americana en obtener un título de medicina")],
        manuscript="~/Downloads/Retratos sin miedo - manuscrito en español.docx",
        marks=dict(contents="Contenido", biblio="Bibliografía", intro="Introducción",
                   blurb="Texto de contraportada", artwork="La obra"),
        t=dict(intro="Introducción", read_intro="Leer la introducción", start_intro="Empieza por la introducción", all="Todos los retratos",
               prev="Anterior", next="Siguiente", first="Primer retrato", portrait_of="Retrato de", read_label="Leer en línea", read_hint="El libro completo está aquí. Elige cualquier retrato para leer la historia.", read_story="Leer su historia",
               nav="Retrato anterior y siguiente", switch="English", switch_short="EN",
               book_alt="El libro Fearless Portraits, de Dan Landau, sobre una mesa de dibujo",
               pending="El texto en español de este capítulo llegará pronto."),
    ),
    "en": dict(
        hidden=False,   # English is public: search engines welcome, link previews when shared
        # the site menu shown at the top of every reading page: (label, where it goes).
        # "BOOK" = this language's grid page, "HOME" = the home page.
        menu=[("Read", "BOOK"), ("Buy", "BOOK#buy"), ("Press", "HOME#press"), ("Author", "HOME#author"),
              ("Studio", "HOME#studio"), ("Contact", "HOME#contact")],
        out="en", chapters="chapters-en", assets="../es/", other="es", intro="introduction",
        buy=dict(title="Buy the Book", link="Buy the book",
                 # the line above the buy buttons at the end of a chapter; pages take turns through this list
                 short=["These stories are better in your hands.",
                        "Screens are fine. The book is better.",
                        "Like these stories? They’re even better on paper.",
                        "The portraits look better on paper. So do the stories."],
                 text="Ready to meet these remarkable women? Available now in hardcover and on Amazon in paperback.",
                 buttons=[("Buy hardcover", "https://shop.ingramspark.com/b/084?params=QTxOvkULoB9L9DqHoeCF1Fn27wyQS8N9NicilmgcP6k"),
                          ("Buy paperback", "https://www.amazon.com/dp/B0GMNX4N43")]),
        title="Fearless Portraits", subtitle="Women Who Dared to Transform the World", hero=EN_HERO_TEXT,
        names=EN_NAMES, about=EN_ABOUT, slugs=EN_SLUGS, fixes=EN_FIXES,
        manuscript="~/Downloads/MANUSCRIPT - Fearless Portraits - final.docx",
        marks=dict(contents="Table of Contents", biblio="Bibliography", intro="Introduction",
                   blurb="Back cover blurb", artwork="Artwork"),
        t=dict(intro="Introduction", read_intro="Read the introduction", start_intro="Start with the introduction", all="All portraits",
               prev="Previous", next="Next", first="First portrait", portrait_of="Portrait of", read_label="Read online", read_hint="The whole book is here. Choose any portrait to read the story.", read_story="Read her story", read_story_group="Read their story",
               nav="Previous and next portrait", switch="Español", switch_short="ES",
               book_alt="The book Fearless Portraits, by Dan Landau, on a drawing table",
               pending="The text of this chapter is coming soon."),
    ),
}
