# Butikstexter för Google Play, ett språk per Play-språkkod. Kör: python3 play-store/listing.py
# Skriver play-store/LISTING.md och APPSTORE.md och kontrollerar teckengränserna (titel 30, kort 80, full 4000).
# Skriv inte "gratis"/"free": appen kan bli betald.
import os

# Plays titel får vara högst 30 tecken; appens fullständiga namn "North American Opera Performances" har 33.
TITLE = "N. American Opera Performances"

L = {
"en-US": ("English (United States)",
 "Opera, ballet and concerts at North America's opera houses – in one list.",
 """Find out what is on at the opera houses and opera festivals of the United States, Canada and Mexico – all in one place, from today onwards.

North American Opera Performances gathers the programs of more than 40 opera companies and festivals, from Houston, Chicago and San Francisco to Toronto, Montréal, Vancouver, Santa Fe and Cooperstown. The list is updated every day from the opera companies' own websites and box offices.

• Choose a city – type Montreal or Montréal, Mexico City or Ciudad de México, the app understands both
• Pick a start date and see what is playing from then on
• Filter by opera company and by genre: opera, operetta, ballet and dance, musical, concert, family
• Search for a work or an opera company
• Tap a performance to read more on the opera company's own page, or go straight to the box office
• Dates and curtain times are always shown in the opera house's local time, wherever you are
• Sold-out and cancelled performances and venues are shown when the opera company publishes them
• Works offline with the most recently downloaded list
• Available in English, Spanish and French

The app covers the larger opera companies and festivals, not every stage in North America, and some opera companies' calendars cannot be read automatically. Always check the time and venue with the opera company before buying tickets.

No advertising, no accounts and no tracking."""),
"es-419": ("Español (Latinoamérica)",
 "Ópera, ballet y conciertos en los teatros de Norteamérica, en una sola lista.",
 """Descubre qué se presenta en los teatros y festivales de ópera de Estados Unidos, Canadá y México, todo en un solo lugar, a partir de hoy.

North American Opera Performances reúne la programación de más de 40 compañías y festivales de ópera, de Houston, Chicago y San Francisco a Toronto, Montreal, Vancouver, Santa Fe y Cooperstown. La lista se actualiza cada día desde los sitios web y las taquillas de las propias compañías.

• Elige una ciudad: escribe Ciudad de México o Mexico City, Montreal o Montréal; la app entiende ambas
• Elige una fecha de inicio y mira qué hay en cartelera a partir de ese día
• Filtra por compañía y por género: ópera, opereta, ballet y danza, musical, concierto, familiar
• Busca una obra o una compañía de ópera
• Toca una función para saber más en la página de la compañía o ir directamente a la taquilla
• Las fechas y horas se muestran siempre en la hora local del teatro, estés donde estés
• Se indican las funciones agotadas y canceladas y los recintos cuando la compañía los publica
• Funciona sin conexión con la última lista descargada
• Disponible en español, inglés y francés

La app incluye las principales compañías y festivales de ópera, no todos los escenarios de Norteamérica, y los calendarios de algunas compañías no se pueden leer automáticamente. Confirma siempre la hora y el lugar con la compañía antes de comprar boletos.

Sin publicidad, sin cuentas y sin rastreo."""),
"fr-CA": ("Français (Canada)",
 "Opéra, ballet et concerts des maisons d'opéra d'Amérique du Nord, en une liste.",
 """Découvrez ce qui est à l'affiche des maisons d'opéra et des festivals d'opéra des États-Unis, du Canada et du Mexique – réunis en un seul endroit, à partir d'aujourd'hui.

North American Opera Performances rassemble la programmation de plus de 40 compagnies et festivals d'opéra, de Houston, Chicago et San Francisco à Toronto, Montréal, Vancouver, Santa Fe et Cooperstown. La liste est mise à jour chaque jour à partir des sites web et des billetteries des compagnies elles-mêmes.

• Choisissez une ville : tapez Montréal ou Montreal, Mexico ou Ciudad de México, l'application comprend les deux
• Choisissez une date de début et voyez ce qui est présenté à partir de ce jour
• Filtrez par compagnie et par genre : opéra, opérette, ballet et danse, comédie musicale, concert, famille
• Cherchez une œuvre ou une compagnie d'opéra
• Touchez une représentation pour en savoir plus sur la page de la compagnie, ou allez directement à la billetterie
• Les dates et heures sont toujours celles de l'heure locale de la salle, où que vous soyez
• Les représentations complètes et annulées et les salles sont indiquées lorsque la compagnie les publie
• Fonctionne hors ligne avec la dernière liste téléchargée
• Offerte en français, en anglais et en espagnol

L'application couvre les principales compagnies et festivals d'opéra, pas toutes les scènes d'Amérique du Nord, et les calendriers de certaines compagnies ne peuvent pas être lus automatiquement. Vérifiez toujours l'heure et le lieu auprès de la compagnie avant d'acheter des billets.

Aucune publicité, aucun compte, aucun pistage."""),
}

# Villkoren (Google kräver att de framgår): tre dygns provperiod, sedan ett engångsköp i Google Play.
TRIAL = {
 "en-GB": "Try the app for three days. After that it is unlocked for good with a one-time purchase in Google Play; without a purchase it stops working when the trial period ends.",
 "sv-SE": "Prova appen i tre dygn. Sedan låses den upp för alltid med ett engångsköp i Google Play; utan köp slutar den fungera när provperioden är slut.",
 "da-DK": "Prøv appen i tre døgn. Derefter låses den op for altid med et engangskøb i Google Play; uden køb holder den op med at virke, når prøveperioden er slut.",
 "no-NO": "Prøv appen i tre døgn. Deretter låses den opp for godt med et engangskjøp i Google Play; uten kjøp slutter den å virke når prøveperioden er over.",
 "fi-FI": "Kokeile sovellusta kolme päivää. Sen jälkeen se avataan pysyvästi kertaostolla Google Playssa; ilman ostoa se lakkaa toimimasta, kun kokeilujakso päättyy.",
 "is-IS": "Prófaðu appið í þrjá daga. Eftir það er það opnað til frambúðar með stakri greiðslu í Google Play; án kaupa hættir það að virka þegar prufutímanum lýkur.",
 "de-DE": "Teste die App drei Tage lang. Danach wird sie mit einem einmaligen Kauf in Google Play dauerhaft freigeschaltet; ohne Kauf funktioniert sie nach Ende des Testzeitraums nicht mehr.",
 "fr-FR": "Essayez l'application pendant trois jours. Elle se débloque ensuite pour de bon avec un achat unique dans Google Play ; sans achat, elle cesse de fonctionner à la fin de la période d'essai.",
 "it-IT": "Prova l'app per tre giorni. Poi si sblocca per sempre con un acquisto unico su Google Play; senza acquisto smette di funzionare alla fine del periodo di prova.",
 "es-ES": "Prueba la app durante tres días. Después se desbloquea para siempre con una compra única en Google Play; sin compra, deja de funcionar cuando termina el periodo de prueba.",
 "pt-PT": "Experimente a app durante três dias. Depois é desbloqueada para sempre com uma compra única no Google Play; sem compra, deixa de funcionar quando o período de teste termina.",
 "nl-NL": "Probeer de app drie dagen. Daarna ontgrendel je hem voorgoed met een eenmalige aankoop in Google Play; zonder aankoop werkt hij niet meer zodra de proefperiode voorbij is.",
 "pl-PL": "Wypróbuj aplikację przez trzy dni. Potem odblokujesz ją na stałe jednorazowym zakupem w Google Play; bez zakupu przestanie działać po zakończeniu okresu próbnego.",
 "cs-CZ": "Vyzkoušejte aplikaci tři dny. Poté ji natrvalo odemknete jednorázovým nákupem v Google Play; bez nákupu přestane fungovat po skončení zkušebního období.",
 "hu-HU": "Próbáld ki az alkalmazást három napig. Utána egyszeri vásárlással véglegesen feloldható a Google Playen; vásárlás nélkül a próbaidőszak végén leáll.",
 "ru-RU": "Попробуйте приложение в течение трёх дней. После этого оно разблокируется навсегда разовой покупкой в Google Play; без покупки оно перестанет работать после окончания пробного периода.",
 "tr-TR": "Uygulamayı üç gün deneyin. Ardından Google Play'de tek seferlik bir satın alma ile kalıcı olarak kilidi açılır; satın alınmazsa deneme süresi bitince çalışmayı durdurur.",
 "en-US": "Try the app for three days. After that it is unlocked for good with a one-time purchase in Google Play; without a purchase it stops working when the trial period ends.",
 "es-419": "Prueba la app durante tres días. Después se desbloquea para siempre con una compra única en Google Play; sin compra, deja de funcionar cuando termina el periodo de prueba.",
 "fr-CA": "Essayez l'application pendant trois jours. Elle se débloque ensuite pour de bon avec un achat unique dans Google Play; sans achat, elle cesse de fonctionner à la fin de la période d'essai.",
}

# Nytt i 1.1: karta, Nära mig, sparade föreställningar med påminnelser och widget (efter femte punkten).
FEATURES = {
 "en-US": ("Map with all the opera houses – tap one to see what is on there",
           "Near me: performances within 50 km (30 miles) of where you are; your location stays on the phone",
           "Save performances with the star and get a reminder the evening before or two hours before",
           "Home screen widget with the next performances"),
 "es-419": ("Mapa con todos los teatros de ópera: toca uno para ver qué se presenta allí",
            "Cerca de mí: funciones a menos de 50 km de donde estás; tu ubicación se queda en el teléfono",
            "Guarda funciones con la estrella y recibe un recordatorio la tarde anterior o dos horas antes",
            "Widget para la pantalla de inicio con las próximas funciones"),
 "fr-CA": ("Carte de toutes les maisons d'opéra – touchez-en une pour voir ce qui y est présenté",
           "Près de moi : les représentations dans un rayon de 50 km; votre position reste sur le téléphone",
           "Enregistrez des représentations avec l'étoile et recevez un rappel la veille au soir ou deux heures avant",
           "Widget pour l'écran d'accueil avec les prochaines représentations"),
}

# App Store: samma villkor, men App Store i stället för Google Play, och att inget dras automatiskt (3.1.1).
NO_AUTO_CHARGE = {
 "en-US": "Nothing is charged automatically.",
 "es-419": "No se cobra nada automáticamente.",
 "fr-CA": "Rien n'est prélevé automatiquement.",
}
STORE_APPLE = {"en-US": ("in Google Play", "in the App Store"), "es-419": ("en Google Play", "en el App Store"),
               "fr-CA": ("dans Google Play", "dans l'App Store")}


def with_features(full: str, code: str) -> str:
    """Lägger in de nya punkterna efter den femte punkten (tryck på en föreställning)."""
    lines = full.split("\n")
    bullets = [i for i, l in enumerate(lines) if l.startswith("• ")]
    assert len(bullets) == 9, (code, len(bullets))
    at = bullets[4] + 1
    return "\n".join(lines[:at] + ["• " + f for f in FEATURES[code]] + lines[at:])


def apple_trial(code: str) -> str:
    a, b = STORE_APPLE[code]
    return TRIAL[code].replace(a, b).replace("Google Play", "App Store") + " " + NO_AUTO_CHARGE[code]


LIMITS = {"title": 30, "short": 80, "full": 4000}


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    problems = []
    out = ["# Google Play – butikstexter för North American Opera Performances", "",
           "Klistra in under *Play Console → Väx → Butiksnärvaro → Huvudbutiksinfo*. Engelska (en-US) är standardspråk;",
           "övriga läggs till under *Hantera översättningar → Lägg till egna översättningar*. Genereras av `listing.py`,",
           "som också kontrollerar Plays teckengränser (titel 30, kort beskrivning 80, fullständig beskrivning 4 000).", "",
           "Appens namn \"North American Opera Performances\" har 33 tecken, så Play-titeln är förkortad till",
           f"\"{TITLE}\" ({len(TITLE)} tecken). Under ikonen på telefonen står \"NA Opera\".", "",
           "Integritetspolicyns adress: https://github.com/Stalbin/north-american-opera-performances/blob/main/PRIVACY.md", "",
           "Grafik: `icon-512.png` (appikon 512×512) och `feature-1024x500.png` (funktionsbild 1024×500) i den här mappen,",
           "gjorda av `gen_icon/play_graphics.py`. Skärmbilder från telefonen (minst 2) laddar du upp själv.", "",
           "## Datasäkerhet (Play Console → Policy → Appinnehåll → Datasäkerhet)", "",
           "- Samlar eller delar appen användardata? **Nej.** Appen hämtar en offentlig datafil och sparar filterval och sparade",
           "  föreställningar lokalt. Positionen (Nära mig) används bara i telefonen för att räkna avstånd och lämnar den aldrig,",
           "  så den räknas inte som insamlad. Om Play frågar varför appen har positionsbehörighet: \"Visa föreställningar",
           "  inom 50 km (Nära mig). Positionen behandlas bara på enheten och sparas eller skickas inte.\"",
           "- Notiser: används bara för påminnelser om föreställningar som användaren själv har sparat.",
           "- Kartbilderna (Android) hämtas från OpenFreeMap; ingen position skickas, bara vilket kartområde som visas.",
           "- Krypteras data under överföring? **Ja** (https till raw.githubusercontent.com).",
           "- Kan användare begära att data raderas? Ingen data samlas in; lokala inställningar raderas när appen avinstalleras.",
           "- Annonser: **Nej**. Målgrupp: alla åldrar, men appen riktar sig inte särskilt till barn.",
           "- Appåtkomst: alla funktioner är tillgängliga utan inloggning.",
           "- Köp i appen: ett engångsköp (produkt-id `unlock_app`) efter tre dygns provperiod; betalningen sköts av Google Play.", ""]
    for code, (lang, short, full) in L.items():
        full = with_features(full, code).rstrip() + "\n\n" + TRIAL[code]
        for key, text in (("title", TITLE), ("short", short), ("full", full)):
            if len(text) > LIMITS[key]:
                problems.append(f"{code} {key}: {len(text)} > {LIMITS[key]}")
        out += [f"## {lang} ({code})", "", f"**Appnamn** ({len(TITLE)} tecken)", "", "```", TITLE, "```", "",
                f"**Kort beskrivning** ({len(short)} tecken)", "", "```", short, "```", "",
                f"**Fullständig beskrivning** ({len(full)} tecken)", "", "```", full, "```", ""]
    open(os.path.join(here, "LISTING.md"), "w", encoding="utf-8").write("\n".join(out))
    write_appstore(here, problems)
    print(f"{len(L)} språk skrivna till play-store/LISTING.md")
    if problems:
        print("FÖR LÅNGT:", *problems, sep="\n  ")
        raise SystemExit(1)


# App Store-språk för Play-koderna
APPLE_LOCALE = {"en-US": "English (U.S.), även English (Canada)", "es-419": "Spanish (Mexico)", "fr-CA": "French (Canada)"}


def write_appstore(here, problems):
    """APPSTORE.md: beskrivning och reklamtext för App Store Connect, med App Store i stället för Google Play."""
    out = ["# App Store – butikstexter för North American Opera Performances", "",
           "Klistra in under *App Store Connect → appen → versionen → (språk)*. Genereras av `listing.py`.",
           "Gränser: namn 30, underrubrik 30, reklamtext 170, beskrivning 4 000 tecken.",
           "Reklamtexten (Promotional Text) är den korta beskrivningen; den kan ändras utan ny granskning.", ""]
    for code, (lang, short, full) in L.items():
        desc = with_features(full, code).rstrip() + "\n\n" + apple_trial(code)
        assert "Google" not in desc, code
        if len(desc) > 4000:
            problems.append(f"App Store {code}: {len(desc)} > 4000")
        if len(short) > 170:
            problems.append(f"App Store {code} reklamtext: {len(short)} > 170")
        out += [f"## {lang} – {APPLE_LOCALE[code]}", "", f"**Reklamtext** ({len(short)} tecken)", "", "```", short, "```", "",
                f"**Beskrivning** ({len(desc)} tecken)", "", "```", desc, "```", ""]
    open(os.path.join(here, "APPSTORE.md"), "w", encoding="utf-8").write("\n".join(out))
    print(f"{len(L)} språk skrivna till play-store/APPSTORE.md")


if __name__ == "__main__":
    main()
