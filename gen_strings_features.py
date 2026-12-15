# Texter för flikarna, kartan, Nära mig, sparade föreställningar, påminnelser och widgeten, på appens tre språk (engelska, spanska, franska).
# Skrivs till en egen fil, values*/strings_features.xml, så att handskrivna strängar i strings.xml inte rörs.
# iPhone-appen läser samma filer (ios/gen_ios.py). Skriv inte "gratis"/"free".
# Kör: python3 gen_strings_features.py android/app/src/main/res
import os
import sys
from xml.sax.saxutils import escape

NEAR_KM = 50  # samma som i apparna

KEYS = ["tab_list", "tab_map", "tab_saved", "near_me", "locating", "location_denied", "within_km", "save", "unsave",
        "saved_upcoming", "saved_past", "saved_clear_past", "saved_empty_title", "saved_empty_text", "saved_help",
        "reminder", "reminder_off", "reminder_evening", "reminder_two_hours", "reminder_both", "reminder_tomorrow",
        "reminder_tomorrow_at", "reminder_starts_at", "reminder_channel", "notifications_off", "remove",
        "map_none", "map_houses", "map_approx", "about_features", "about_osm",
        "widget_next", "widget_saved", "widget_none", "widget_description", "widget_country"]

T = {
"en": ("Performances", "Map", "Saved", "Near me", "Locating …",
       "The app has no access to your location. You can change this in the phone's settings.",
       "%1$s within %2$d km (30 miles)", "Save and remind me", "Remove from saved",
       "Upcoming", "Earlier", "Clear", "No saved performances",
       "Save the performances you want to see with the star. They are collected here, and you get a reminder before they start.",
       "Tap the star on a performance to save it. The reminder comes as a notification on the phone.",
       "Reminder", "No reminder", "The evening before (6 pm)", "Two hours before", "The evening before and two hours before",
       "Tomorrow", "Tomorrow at %1$s", "Starts at %1$s · %2$s", "Reminders",
       "Notifications are turned off for the app. Open settings", "Remove",
       "No performances with a location on the map", "Opera houses on the map: %1$d",
       "The location is approximate (the city of %1$s).",
       "Save performances with the star and you get a reminder before they start. The map shows where the opera houses are, and Near me shows performances within 50 km (30 miles). Your location is used only on the phone and is not stored.",
       "Map data: © OpenStreetMap contributors (ODbL)",
       "Next performances", "Saved performances", "No upcoming performances",
       "The next performances in a country you choose.", "Country"),
"fr": ("Représentations", "Carte", "Enregistrées", "Près de moi", "Localisation …",
       "L'app n'a pas accès à votre position. Vous pouvez le modifier dans les réglages du téléphone.",
       "%1$s dans un rayon de %2$d km", "Enregistrer et me rappeler", "Retirer des enregistrées",
       "À venir", "Passées", "Effacer", "Aucune représentation enregistrée",
       "Enregistrez avec l'étoile les représentations que vous voulez voir. Elles sont réunies ici et vous recevez un rappel avant qu'elles commencent.",
       "Touchez l'étoile d'une représentation pour l'enregistrer. Le rappel arrive sous forme de notification sur le téléphone.",
       "Rappel", "Aucun rappel", "La veille au soir (18 h)", "Deux heures avant", "La veille au soir et deux heures avant",
       "Demain", "Demain à %1$s", "Commence à %1$s · %2$s", "Rappels",
       "Les notifications sont désactivées pour l'app. Ouvrir les réglages", "Retirer",
       "Aucune représentation localisée sur la carte", "Maisons d'opéra sur la carte : %1$d",
       "L'emplacement est approximatif (la ville de %1$s).",
       "Enregistrez des représentations avec l'étoile pour recevoir un rappel avant qu'elles commencent. La carte montre où se trouvent les maisons d'opéra, et Près de moi affiche les représentations dans un rayon de 50 km. Votre position n'est utilisée que sur le téléphone et n'est pas conservée.",
       "Données cartographiques : © contributeurs d'OpenStreetMap (ODbL)",
       "Prochaines représentations", "Représentations enregistrées", "Aucune représentation à venir",
       "Les prochaines représentations dans le pays de votre choix.", "Pays"),
"es": ("Funciones", "Mapa", "Guardadas", "Cerca de mí", "Buscando ubicación …",
       "La app no tiene acceso a tu ubicación. Puedes cambiarlo en los ajustes del teléfono.",
       "%1$s a menos de %2$d km", "Guardar y recordármelo", "Quitar de guardadas",
       "Próximas", "Anteriores", "Borrar", "No hay funciones guardadas",
       "Guarda con la estrella las funciones que quieras ver. Se reúnen aquí y recibes un recordatorio antes de que empiecen.",
       "Toca la estrella de una función para guardarla. El recordatorio llega como notificación en el teléfono.",
       "Recordatorio", "Sin recordatorio", "La tarde anterior (18:00)", "Dos horas antes", "La tarde anterior y dos horas antes",
       "Mañana", "Mañana a las %1$s", "Empieza a las %1$s · %2$s", "Recordatorios",
       "Las notificaciones están desactivadas para la app. Abrir ajustes", "Quitar",
       "No hay funciones con ubicación en el mapa", "Teatros de ópera en el mapa: %1$d",
       "La ubicación es aproximada (la ciudad de %1$s).",
       "Guarda funciones con la estrella y recibirás un recordatorio antes de que empiecen. El mapa muestra dónde están los teatros de ópera y Cerca de mí muestra las funciones a menos de 50 km. Tu ubicación solo se usa en el teléfono y no se guarda.",
       "Datos del mapa: © colaboradores de OpenStreetMap (ODbL)",
       "Próximas funciones", "Funciones guardadas", "No hay próximas funciones",
       "Las próximas funciones en el país que elijas.", "País"),
}

FOLDERS = {"en": "values", "es": "values-es", "fr": "values-fr"}

for _l, _v in T.items():
    assert len(_v) == len(KEYS), (_l, len(_v))
    _all = " ".join(_v).lower()
    assert not any(w in _all for w in ("gratis", " free", "kostenlos", "ücretsiz", "бесплатн")), _l
    assert f"{NEAR_KM} " in _v[KEYS.index("about_features")], _l


def aesc(s):
    return escape(s).replace("'", "\\'").replace('"', '\\"')


def main(res):
    for code, folder in FOLDERS.items():
        v = T["nb" if code == "no" else code]
        lines = ['<?xml version="1.0" encoding="utf-8"?>',
                 "<!-- Skapad av gen_strings_features.py; ändra där. -->", "<resources>"]
        lines += [f'    <string name="{k}">{aesc(s)}</string>' for k, s in zip(KEYS, v)]
        lines.append("</resources>")
        os.makedirs(os.path.join(res, folder), exist_ok=True)
        with open(os.path.join(res, folder, "strings_features.xml"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    print("ok", len(FOLDERS), "mappar")


if __name__ == "__main__":
    main(sys.argv[1])
