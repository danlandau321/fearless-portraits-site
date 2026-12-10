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
        ("behishta-khairuddin", "Behishta Khairuddin", "Behishta Khairuddin", "Behishta.jpg", "38% 35%"),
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
}

# Opening text on the grid page: a cut-down of the back-cover blurb (same wording as the
# manuscript, with sentences removed). Set to None to use the manuscript's full blurb.
HERO_TEXT = [
    "Conoce a la niña de siete años que desafió a una cadena de tiendas multimillonaria con una simple carta escrita a mano, a la científica ganadora del Premio Nobel cuyas investigaciones, rechazadas durante décadas, se convirtieron en una vacuna que salvó vidas, y a la mujer que se arriesgó a ser torturada y ejecutada para sacar en secreto su maestría bajo el régimen talibán.",
    "Son solo tres de las 37 mujeres extraordinarias que este libro celebra. En sus rostros y en sus caminos descubrimos un hilo común: una valentía que va más allá de la época y de las circunstancias. Este libro es una invitación a encontrar esa misma valentía dentro de ti.",
]

# The Spanish title shown on every page. This wins over the title on the first line of the
# manuscript (which still said "Retratos sin miedo" on 10 Dec 2026). Set to None to use the manuscript's.
BOOK_TITLE = "Retratos sin temor"
