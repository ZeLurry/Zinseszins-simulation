# Arbeitsschritte des Projekts
    # 1. Grundgerüst und Berechnung         (done)
    # 2. Erste Visualisierung               (done)
    # 3. Interaktive Eingaben               (working on)
    # 4. Dynamisches Diagramm und Vergleich (working on)
    # 5. Sparziel und Benutzeroberfläche
    # 6. Testing und Feinschliff

# Bibliothek von Matplotlib zur Darstellung von Diagrammen
import matplotlib

    # Werkzeugleiste von Matplotlib ausblenden
matplotlib.rcParams["toolbar"] = "None"

import matplotlib.pyplot as plt

# Dunkles Design für die gesamte Anwendung aktivieren
plt.style.use("dark_background")
    # Import des Slider-Elements für interaktive Eingaben
from matplotlib.widgets import Slider
from matplotlib.patches import FancyBboxPatch
# --------------------------------------------------
# Arbeitsschritt 1: Grundgerüst und Berechnung
# --------------------------------------------------
# Funktion Berechnung des Endkapitals mit Zinseszins
def berechne_zinseszins(startkapital, zinssatz, laufzeit):
    endkapital = startkapital * (1 + zinssatz / 100) ** laufzeit
    return endkapital

    # Festlegung der Ausgangswerte für die Berechnung
startkapital = 1000
zinssatz = 5
laufzeit = 10

    # Funktion zur Berechnung des Endkapitals
endkapital = berechne_zinseszins(startkapital, zinssatz, laufzeit)

# --------------------------------------------------
# Arbeitsschritt 2: Erste Visualisierung 
# --------------------------------------------------
# Erstellung zwei leere Listen
jahre = []
kapitalwerte = []

    # Ergebnis auf zwei Nachkommastellen gerundet
for jahr in range(laufzeit + 1):
    kapital = berechne_zinseszins(startkapital, zinssatz, jahr)

    # Jahr und berechneten Kapitalwert in den Listen speichern
    jahre.append(jahr)
    kapitalwerte.append(kapital)

# --------------------------------------------------
# Aufbau des Programmfensters
# --------------------------------------------------

# Fenster erstellen und Hintergrund dunkel färben
fig = plt.figure(figsize=(14, 8))
fig.patch.set_facecolor("#0F172A")

# Titel des Programmfensters
fig.canvas.manager.set_window_title("Zinseszins-Simulation")

# Titel des Programms
fig.suptitle(
    "Zinseszins erleben",
    fontsize=18,
    fontweight="bold"
)
# Funktion zum Erstellen eines Rahmens
def erstelle_rahmen(position):
    rahmen = FancyBboxPatch(
        (position[0], position[1]),
        position[2],
        position[3],
        boxstyle="round,pad=0.01",
        transform=fig.transFigure,
        facecolor="#1E293B",
        edgecolor="#475569",
        linewidth=1.5,
        zorder=-1
    )
    fig.add_artist(rahmen)

# Rahmen links und rechts
erstelle_rahmen([0.04, 0.07, 0.32, 0.82])
erstelle_rahmen([0.40, 0.07, 0.56, 0.82])
# --------------------------------------------------
# Rechter Bereich: Diagramm
# --------------------------------------------------

# Position des Diagramms:
# [links, unten, Breite, Höhe]
# Diagramm mit mehr Abstand zum linken Bereich
ax = fig.add_axes([0.46, 0.18, 0.45, 0.60])

# Kapitalentwicklung als hellblaue Linie darstellen
linie, = ax.plot(
    jahre,
    kapitalwerte,
    linewidth=2.5,
    color="#38BDF8"
)

# Beschriftung des Diagramms
ax.set_title("Entwicklung des Sparguthabens")
ax.set_xlabel("Jahre")
ax.set_ylabel("Kapital in CHF")

# Gitternetz zur besseren Lesbarkeit
ax.grid(True)
# Markierung auf der Diagrammlinie
markierung, = ax.plot(
    [], [],
    marker="o",
    markersize=8,
    color="#38BDF8",
    linestyle="None",
    visible=False
)

# Info-Kachel
infokachel = ax.annotate(
    "",
    xy=(0, 0),
    xytext=(15, 15),
    textcoords="offset points",
    fontsize=10,
        color="white",
    bbox=dict(
        boxstyle="round,pad=0.5",
        facecolor="#0F172A",
        edgecolor="#38BDF8"
    ),
    visible=False
)

# --------------------------------------------------
# Linker Bereich: Werte und Slider
# --------------------------------------------------

# Überschrift des Bedienbereichs
fig.text(
    0.07,
    0.87,
    "Einstellungen",
    fontsize=15,
    fontweight="bold"
)

# --------------------------------------------------
# Startkapital
# --------------------------------------------------

fig.text(
    0.07,
    0.80,
    "Startkapital",
    fontsize=11
)

# Feld zur Anzeige des aktuellen Startkapitals
text_startkapital = fig.text(
    0.07,
    0.755,
    f"{startkapital:.0f} CHF",
    fontsize=12,
    color="white",
    bbox=dict(
        boxstyle="round,pad=0.5",
        facecolor="#0F172A",
        edgecolor="#475569"
    )
)

# Bereich für den Slider des Startkapitals
achse_startkapital = fig.add_axes(
    [0.07, 0.69, 0.27, 0.035]
)

# Slider für das Startkapital
slider_startkapital = Slider(
    achse_startkapital,
    "",
    100,
    10000,
    valinit=startkapital,
    valstep=100
)
# Automatische Zahl rechts vom Slider ausblenden
slider_startkapital.valtext.set_visible(False)
# --------------------------------------------------
# Zinssatz
# --------------------------------------------------

fig.text(
    0.07,
    0.62,
    "Zinssatz",
    fontsize=11
)

# Feld zur Anzeige des aktuellen Zinssatzes
text_zinssatz = fig.text(
    0.07,
    0.575,
    f"{zinssatz:.1f} %",
    fontsize=12,
    color="white",
    bbox=dict(
        boxstyle="round,pad=0.5",
        facecolor="#0F172A",
        edgecolor="#475569"
    )
)

# Bereich für den Slider des Zinssatzes
achse_zinssatz = fig.add_axes(
    [0.07, 0.51, 0.27, 0.035]
)

# Slider für den Zinssatz
slider_zinssatz = Slider(
    achse_zinssatz,
    "",
    0,
    10,
    valinit=zinssatz,
    valstep=0.1
)

# Automatische Zahl rechts vom Slider ausblenden
slider_zinssatz.valtext.set_visible(False)
# --------------------------------------------------
# Laufzeit
# --------------------------------------------------

fig.text(
    0.07,
    0.44,
    "Laufzeit",
    fontsize=11
)

# Feld zur Anzeige der aktuellen Laufzeit
text_laufzeit = fig.text(
    0.07,
    0.395,
    f"{laufzeit} Jahre",
    fontsize=12,
    color="white",
    bbox=dict(
        boxstyle="round,pad=0.5",
        facecolor="#0F172A",
        edgecolor="#475569"
    )
)

# Bereich für den Slider der Laufzeit
achse_laufzeit = fig.add_axes(
    [0.07, 0.33, 0.27, 0.035]
)

# Slider für die Laufzeit
slider_laufzeit = Slider(
    achse_laufzeit,
    "",
    1,
    100,
    valinit=laufzeit,
    valstep=1
)
# Automatische Zahl rechts vom Slider ausblenden
slider_laufzeit.valtext.set_visible(False)
# --------------------------------------------------
# Formel
# --------------------------------------------------

fig.text(
    0.07,
    0.255,
    "Zinseszinsformel",
    fontsize=11,
    fontweight="bold"
)

# Formel mit den momentan gewählten Werten
text_formel = fig.text(
    0.07,
    0.205,
    (
        rf"$K_{{{laufzeit}}} = "
        rf"{startkapital:.0f} \cdot "
        rf"(1 + \frac{{{zinssatz:.1f}}}{{100}})"
        rf"^{{{laufzeit}}}$"
    ),
    fontsize=13
)

# --------------------------------------------------
# Ergebnis
# --------------------------------------------------
# Beschreibung des Ergebnisses
text_ergebnis_titel = fig.text(
    0.07, 0.145,
    f"Endkapital nach {laufzeit} Jahren:",
    fontsize=11
)

# Endkapital separat darstellen
text_ergebnis = fig.text(
    0.07, 0.105,
    f"{endkapital:.2f} CHF",
    fontsize=15,
    fontweight="bold",
    color="#38BDF8"
)

# Zwei Unterstreichungen erstellen
linie_unten_1, = plt.plot(
    [], [],
    color="#38BDF8",
    linewidth=1.5,
    transform=fig.transFigure,
    clip_on=False
)

linie_unten_2, = plt.plot(
    [], [],
    color="#38BDF8",
    linewidth=1.5,
    transform=fig.transFigure,
    clip_on=False
)

# Unterstreichungen an die Breite des Ergebnisses anpassen
def unterstreiche_ergebnis():
    renderer = fig.canvas.get_renderer()
    textbereich = text_ergebnis.get_window_extent(renderer=renderer)
    umrechnung = fig.transFigure.inverted()

    links, _ = umrechnung.transform(
        (textbereich.x0, textbereich.y0)
    )
    rechts, _ = umrechnung.transform(
        (textbereich.x1, textbereich.y0)
    )

    linie_unten_1.set_data(
        [links, rechts], [0.095, 0.095]
    )
    linie_unten_2.set_data(
        [links, rechts], [0.090, 0.090]
    )

# --------------------------------------------------
# Arbeitsschritt 3 / 4:
# Aktualisierung durch die Slider
# --------------------------------------------------

def aktualisiere_diagramm(wert):

    # Aktuelle Werte aus den Slidern auslesen
    neues_startkapital = slider_startkapital.val
    neuer_zinssatz = slider_zinssatz.val
    neue_laufzeit = int(slider_laufzeit.val)

    # Neue Listen für die Kapitalentwicklung
    neue_jahre = []
    neue_kapitalwerte = []

    # Kapital für jedes Jahr neu berechnen
    for jahr in range(neue_laufzeit + 1):

        kapital = berechne_zinseszins(
            neues_startkapital,
            neuer_zinssatz,
            jahr
        )

        neue_jahre.append(jahr)
        neue_kapitalwerte.append(kapital)

    # Diagrammlinie mit den neuen Werten aktualisieren
    linie.set_data(
        neue_jahre,
        neue_kapitalwerte
    )
    # Info-Kachel nach einer Slideränderung ausblenden
    markierung.set_visible(False)
    infokachel.set_visible(False)
    # Achsen an die neue Kapitalentwicklung anpassen
    ax.relim()
    ax.autoscale_view()

    # ----------------------------------------------
    # Wertefelder aktualisieren
    # ----------------------------------------------

    text_startkapital.set_text(
        f"{neues_startkapital:.0f} CHF"
    )

    text_zinssatz.set_text(
        f"{neuer_zinssatz:.1f} %"
    )

    text_laufzeit.set_text(
        f"{neue_laufzeit} Jahre"
    )

    # ----------------------------------------------
    # Formel aktualisieren
    # ----------------------------------------------

    text_formel.set_text(
        (
            rf"$K_{{{neue_laufzeit}}} = "
            rf"{neues_startkapital:.0f} \cdot "
            rf"(1 + \frac{{{neuer_zinssatz:.1f}}}{{100}})"
            rf"^{{{neue_laufzeit}}}$"
        )
    )

    # ----------------------------------------------
    # Endkapital neu berechnen
    # ----------------------------------------------

    neues_endkapital = berechne_zinseszins(
        neues_startkapital,
        neuer_zinssatz,
        neue_laufzeit
    )

    # Ergebnis im Programmfenster aktualisieren
    text_ergebnis_titel.set_text(
        f"Endkapital nach {neue_laufzeit} Jahren:"
    )

    text_ergebnis.set_text(
        f"{neues_endkapital:.2f} CHF"
    )

    # Unterstreichung an das neue Ergebnis anpassen
    fig.canvas.draw()
    unterstreiche_ergebnis()

    # Diagramm neu zeichnen
    fig.canvas.draw_idle()

# --------------------------------------------------
# Slider mit der Aktualisierungsfunktion verbinden
# --------------------------------------------------

slider_startkapital.on_changed(
    aktualisiere_diagramm
)

slider_zinssatz.on_changed(
    aktualisiere_diagramm
)

slider_laufzeit.on_changed(
    aktualisiere_diagramm
)

# --------------------------------------------------
# Anzeige des fertigen Fensters
# --------------------------------------------------
# Erste Unterstreichung zeichnen
fig.canvas.draw()
unterstreiche_ergebnis()
# Funktion zur Anzeige der Diagrammhilfe
def zeige_diagrammhilfe(event):

    # Prüfen, ob die Maus im Diagramm ist
    if event.inaxes != ax or event.xdata is None:
        markierung.set_visible(False)
        infokachel.set_visible(False)
        fig.canvas.draw_idle()
        return

    # Aktuelle Sliderwerte auslesen
    aktuelles_startkapital = slider_startkapital.val
    aktueller_zinssatz = slider_zinssatz.val
    aktuelle_laufzeit = int(slider_laufzeit.val)

    # Nächstgelegenes Jahr bestimmen
    jahr = round(event.xdata)

    if jahr < 0 or jahr > aktuelle_laufzeit:
        markierung.set_visible(False)
        infokachel.set_visible(False)
        fig.canvas.draw_idle()
        return

    # Kapital für dieses Jahr berechnen
    kapital = berechne_zinseszins(
        aktuelles_startkapital,
        aktueller_zinssatz,
        jahr
    )

    # Abstand zwischen Maus und Kurvenpunkt berechnen
    punkt_pixel = ax.transData.transform((jahr, kapital))

    abstand = (
        (event.x - punkt_pixel[0]) ** 2
        + (event.y - punkt_pixel[1]) ** 2
    ) ** 0.5

    # Kachel nur nahe am Punkt anzeigen
    if abstand < 20:
        markierung.set_data([jahr], [kapital])
        markierung.set_visible(True)

        infokachel.xy = (jahr, kapital)
        infokachel.set_text(
            f"Jahr: {jahr}\n"
            f"Kapital: {kapital:.2f} CHF"
        )
        infokachel.set_visible(True)
    else:
        markierung.set_visible(False)
        infokachel.set_visible(False)

    fig.canvas.draw_idle()


# Mausbewegung mit der Funktion verbinden
fig.canvas.mpl_connect(
    "motion_notify_event",
    zeige_diagrammhilfe
)

plt.show()