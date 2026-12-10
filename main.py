# ============================================================
# Verwendete Bibliotheken
# ============================================================
#
# Matplotlib:
# Externe Python-Bibliothek zur grafischen Darstellung,
# Erstellung interaktiver Elemente und Gestaltung des
# Programmfensters.
# Quelle: https://matplotlib.org/
#
# math:
# Bestandteil der Python-Standardbibliothek.
# Verwendung zur mathematischen Überprüfung von Eingabewerten.
# Quelle: https://docs.python.org/3/library/math.html
#
# ============================================================

# ============================================================
# Deklaration der Nutzung generativer KI-Systeme
# Modul Projekt Applikation, HS26
# ============================================================
#
# Eingesetztes KI-System: ChatGPT (OpenAI)
#
# Ideenfindung und Konzeption:
# Unterstützung bei der Konkretisierung der Projektidee sowie
# bei der Strukturierung und Planung der sechs Arbeitsschritte.
#
# Erstellung von Programmcode:
# Unterstützung durch Codebeispiele und Lösungsvorschläge
# zur Umsetzung verschiedener Funktionen und Interaktionen.
#
# Korrekturen von Code-Bausteinen:
# Unterstützung bei der Fehlersuche, Fehlerbehebung und
# Anpassung einzelner Codeabschnitte.
#
# Interpretation von Code:
# Erklärungen zur Funktionsweise von Python-Befehlen,
# Funktionen, Bibliotheken und interaktiven Elementen.
#
# Erstellung von Visualisierungen:
# Unterstützung bei der Auswahl und Verwendung von Matplotlib
# sowie bei der Umsetzung des Diagramms, der Benutzeroberfläche
# und der interaktiven Diagrammhilfe.
#
# Text- / Code-Formulierung:
# Unterstützung bei der Formulierung von Code-Kommentaren,
# Commit-Nachrichten und der Projektdokumentation.
#
# Überarbeitung und Korrektur:
# Unterstützung bei der Überprüfung, Strukturierung und
# Optimierung des Programmcodes.
#
# Weitere Einsatzbereiche:
# Unterstützung bei der Einarbeitung in Git, GitHub und
# Visual Studio Code sowie bei technischen Schwierigkeiten.
#
# Eigenleistung und Verantwortung:
# Die KI-generierten Vorschläge und Codebeispiele wurden
# von uns nachvollzogen, in das Programm eingebunden,
# überprüft, angepasst und weiterentwickelt.
# Die gestalterischen und funktionalen Entscheidungen sowie
# die Verantwortung für das Endprodukt liegen bei uns.
#
# ============================================================

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Strukturierung des Entwicklungsprozesses in sechs
# aufeinander aufbauende und dokumentierbare Arbeitsschritte.
# Prompt (sinngemäss): Teile das Projekt in fünf bis sechs sinnvolle Arbeitsschritte für die Dokumentation auf GitHub auf.

# Arbeitsschritte des Projekts
    # 1. Grundgerüst und Berechnung         (done)
    # 2. Erste Visualisierung               (done)
    # 3. Interaktive Eingaben               (done)
    # 4. Dynamisches Diagramm und Vergleich (done)
    # 5. Sparziel und Benutzeroberfläche    (done)
    # 6. Testing und Feinschliff            (done)

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Unterstützung bei der Auswahl geeigneter Bibliotheken
# und bei der Verwendung der benötigten Matplotlib-Elemente.
# Prompt (sinngemäss): Welche Python-Bibliotheken eignen sich für ein interaktives Diagramm mit Slidern und Eingabefeldern?

# Bibliothek von Matplotlib zur Darstellung von Diagrammen
import matplotlib
# Bibliothek für mathematische Prüfungen
import math

    # Werkzeugleiste von Matplotlib ausblenden
matplotlib.rcParams["toolbar"] = "None"

import matplotlib.pyplot as plt

# Dunkles Design für die gesamte Anwendung aktivieren
plt.style.use("dark_background")
    # Import des Slider-Elements für interaktive Eingaben
from matplotlib.widgets import Slider, TextBox, Button
from matplotlib.patches import FancyBboxPatch
# --------------------------------------------------
# Arbeitsschritt 1: Grundgerüst und Berechnung
# --------------------------------------------------

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Codevorschlag und Erklärung zur Umsetzung der
# Zinseszinsberechnung als eigenständige Python-Funktion.
# Prompt (sinngemäss): Hilf uns bei der Programmierung und Strukturierung der Zinseszinsberechnung in Python.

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

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Unterstützung bei der Berechnung und grafischen
# Darstellung der Kapitalentwicklung über mehrere Jahre.
# Prompt (sinngemäss): Wie kann die Kapitalentwicklung mit Matplotlib in einem Liniendiagramm dargestellt werden?

jahre = []
kapitalwerte = []

    # Berechnung der Kapitalentwicklung für jedes Jahr
for jahr in range(laufzeit + 1):
    kapital = berechne_zinseszins(startkapital, zinssatz, jahr)

    # Jahr und berechneten Kapitalwert in den Listen speichern
    jahre.append(jahr)
    kapitalwerte.append(kapital)

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Codevorschläge zur Umsetzung unserer eigenen
# Projektskizze, zur Positionierung der Elemente und zur
# Gestaltung der Benutzeroberfläche im Dark Mode.
# Prompt (sinngemäss): Passe das Programmfenster unserer Skizze an, mit Einstellungen links und einem Diagramm rechts. Ergänze einen Dark Mode und Rahmen um die beiden Bereiche.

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
ax.set_title(
    "Entwicklung des Sparguthabens",
    pad=15
    )
ax.set_xlabel("Jahre")
ax.set_ylabel("Kapital in CHF")

# Gitternetz zur besseren Lesbarkeit
ax.grid(True)

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Codevorschläge zur Erstellung einer Markierung
# und einer dynamischen Info-Kachel im Diagramm.
# Prompt (sinngemäss): Beim Berühren der Diagrammlinie sollen das entsprechende Jahr und der Kapitalwert angezeigt werden.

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

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Unterstützung durch Codebeispiele zur Erstellung
# und Positionierung von Slidern und Texteingabefeldern.
# Prompt (sinngemäss): Erstelle Eingabefelder für Startkapital, Zinssatz und Laufzeit mit jeweils einem Slider darunter. Die Werte sollen auch direkt eingegeben werden können.

# --------------------------------------------------
# Linker Bereich: Werte und Slider
# --------------------------------------------------

# Überschrift des Bedienbereichs
fig.text(
    0.07,
    0.85,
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

# Position und Grösse des Eingabefeldes für das Startkapital
achse_eingabe_startkapital = fig.add_axes(
    [0.07, 0.745, 0.15, 0.04]
)

# Eingabefeld zur direkten Eingabe des Startkapitals
text_startkapital = TextBox(
    achse_eingabe_startkapital,
    "",
    initial=f"{startkapital:.0f}",
    color="#0F172A",
    hovercolor="#334155"
)

# Farbe des Rahmens festlegen
for rahmen in achse_eingabe_startkapital.spines.values():
    rahmen.set_color("#475569")

# Einheit neben dem Eingabefeld anzeigen
fig.text(0.23, 0.755, "CHF", fontsize=11)

# Bereich für den Slider des Startkapitals
achse_startkapital = fig.add_axes(
    [0.07, 0.69, 0.27, 0.035]
)

# Slider für das Startkapital
slider_startkapital = Slider(
    achse_startkapital,
    "",
    0,
    startkapital * 2,
    valinit=startkapital,
    valstep=1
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

# Position und Grösse des Eingabefeldes für den Zinssatz
achse_eingabe_zinssatz = fig.add_axes(
    [0.07, 0.565, 0.15, 0.04]
)

# Eingabefeld zur direkten Eingabe des Zinssatzes
text_zinssatz = TextBox(
    achse_eingabe_zinssatz,
    "",
    initial=f"{zinssatz:.1f}",
    color="#0F172A",
    hovercolor="#334155"
)

# Farbe des Rahmens festlegen
for rahmen in achse_eingabe_zinssatz.spines.values():
    rahmen.set_color("#475569")

# Einheit neben dem Eingabefeld anzeigen
fig.text(0.23, 0.575, "%", fontsize=11)

# Bereich für den Slider des Zinssatzes
achse_zinssatz = fig.add_axes(
    [0.07, 0.51, 0.27, 0.035]
)

# Slider für den Zinssatz
slider_zinssatz = Slider(
    achse_zinssatz,
    "",
    0,
    zinssatz * 2,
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

# Position und Grösse des Eingabefeldes für die Laufzeit
achse_eingabe_laufzeit = fig.add_axes(
    [0.07, 0.385, 0.15, 0.04]
)

# Eingabefeld zur direkten Eingabe der Laufzeit
text_laufzeit = TextBox(
    achse_eingabe_laufzeit,
    "",
    initial=f"{laufzeit}",
    color="#0F172A",
    hovercolor="#334155"
)

# Farbe des Rahmens festlegen
for rahmen in achse_eingabe_laufzeit.spines.values():
    rahmen.set_color("#475569")

# Einheit neben dem Eingabefeld anzeigen
fig.text(0.23, 0.395, "Jahre", fontsize=11)

# Bereich für den Slider der Laufzeit
achse_laufzeit = fig.add_axes(
    [0.07, 0.33, 0.27, 0.035]
)

# Slider für die Laufzeit
slider_laufzeit = Slider(
    achse_laufzeit,
    "",
    0,
    laufzeit * 2,
    valinit=laufzeit,
    valstep=1
)

# Automatische Zahl rechts vom Slider ausblenden
slider_laufzeit.valtext.set_visible(False)

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Codevorschläge zur Darstellung einer dynamischen
# mathematischen Formel und des berechneten Endkapitals.
# Prompt (sinngemäss): Stelle die Zinseszinsformel mit den aktuellen Eingabewerten dar und zeige darunter das Ergebnis.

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

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Unterstützung bei der dynamischen Anpassung der
# doppelten Unterstreichung an die Breite des Ergebnisses.
# Prompt (sinngemäss): Das berechnete Endkapital soll doppelt unterstrichen werden, unabhängig von der Länge der Zahl.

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

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Codevorschläge zur Synchronisierung der Eingabefelder
# und Slider sowie zur dynamischen Aktualisierung des Diagramms,
# der Formel und des Endkapitals.
# Prompt (sinngemäss): Wie können die Slider und Eingabefelder miteinander verbunden werden, damit sich alle angezeigten Werte und das Diagramm automatisch aktualisieren?

# Eingabefeld aktualisieren, ohne erneut eine Eingabe auszulösen
def aktualisiere_textfeld(textfeld, wert):
    textfeld.eventson = False
    textfeld.set_val(wert)
    textfeld.eventson = True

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

        # Eingabefelder mit den aktuellen Sliderwerten aktualisieren
    aktualisiere_textfeld(
        text_startkapital,
        f"{neues_startkapital:.0f}"
    )

    aktualisiere_textfeld(
        text_zinssatz,
        f"{neuer_zinssatz:.1f}"
    )

    aktualisiere_textfeld(
        text_laufzeit,
        f"{neue_laufzeit}"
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

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Codevorschläge zur Überprüfung von Zahleneingaben
# und zur dynamischen Anpassung der Wertebereiche der Slider.
# Prompt (sinngemäss): Der manuell eingegebene Wert soll sich jeweils in der Mitte des Sliders befinden, anstatt durch einen festen maximalen Wert eingeschränkt zu werden.

# Eingegebenen Wert überprüfen und Sliderbereich dynamisch anpassen
def verarbeite_eingabe(text, slider):

    try:
        # Eingabetext in eine Zahl umwandeln
        wert = float(text.replace(",", "."))

        # Negative und nicht endliche Werte verhindern
        if wert < 0 or not math.isfinite(wert):
            aktualisiere_diagramm(None)
            return

        # Startkapital und Laufzeit auf ganze Zahlen runden
        if slider is slider_startkapital or slider is slider_laufzeit:
            wert = round(wert)

        # Zinssatz auf eine Nachkommastelle runden
        elif slider is slider_zinssatz:
            wert = round(wert, 1)

        # Prüfen, ob das Endkapital noch berechnet werden kann
        test_startkapital = wert if slider is slider_startkapital else slider_startkapital.val
        test_zinssatz = wert if slider is slider_zinssatz else slider_zinssatz.val
        test_laufzeit = int(wert if slider is slider_laufzeit else slider_laufzeit.val)

        testkapital = berechne_zinseszins(
            test_startkapital,
            test_zinssatz,
            test_laufzeit
        )

        if not math.isfinite(testkapital):
            aktualisiere_diagramm(None)
            return

        # Neuen Wertebereich des Sliders festlegen
        # Der eingegebene Wert befindet sich in der Mitte
        slider.valmin = 0
        slider.valmax = wert * 2 if wert > 0 else 10

        # Sichtbaren Bereich des Sliders aktualisieren
        slider.ax.set_xlim(slider.valmin, slider.valmax)

        # Neuen Wert an den Slider übergeben
        slider.set_val(wert)

    except (ValueError, OverflowError):

        # Bei ungültigen Eingaben bisherigen Wert beibehalten
        aktualisiere_diagramm(None)

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Unterstützung bei der Verwendung von Ereignisfunktionen
# und Lambda-Ausdrücken zur Verknüpfung der interaktiven Elemente.
# Prompt (sinngemäss): Wie können Slider und Texteingabefelder mit den entsprechenden Aktualisierungsfunktionen verbunden werden?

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

# Eingabefelder mit den jeweiligen Slidern verbinden
# Die Eingabe wird beim Bestätigen mit Enter verarbeitet

text_startkapital.on_submit(
    lambda text: verarbeite_eingabe(
        text, slider_startkapital
    )
)

text_zinssatz.on_submit(
    lambda text: verarbeite_eingabe(
        text, slider_zinssatz
    )
)

text_laufzeit.on_submit(
    lambda text: verarbeite_eingabe(
        text, slider_laufzeit
    )
)

# --------------------------------------------------
# Anzeige des fertigen Fensters
# --------------------------------------------------
# Erste Unterstreichung zeichnen
fig.canvas.draw()
unterstreiche_ergebnis()

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Codevorschläge zur Erkennung der Mausposition,
# zur Berechnung des nächstgelegenen Kurvenpunkts und zur
# Anzeige der entsprechenden Kapitalwerte.
# Prompt (sinngemäss): Beim Berühren der Diagrammlinie mit der Maus soll eine Info-Kachel mit Jahr und Kapital erscheinen.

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

# KI-Unterstützung: ChatGPT (OpenAI)
# Nutzung: Codevorschlag zur Erstellung eines Reset-Knopfes,
# der die ursprünglichen Werte und Sliderbereiche wiederherstellt.
# Prompt: Ein reset knopf wäre jetzt noch gut.

# --------------------------------------------------
# Reset-Knopf
# --------------------------------------------------

# Position und Grösse des Reset-Knopfes festlegen
achse_reset = fig.add_axes([0.25, 0.82, 0.09, 0.04])

# Reset-Knopf erstellen und farblich gestalten
button_reset = Button(
    achse_reset,
    "Reset",
    color="#0F172A",
    hovercolor="#334155"
)

# Schrift und Rahmen des Knopfes gestalten
button_reset.label.set_color("white")
button_reset.label.set_fontsize(10)

for rahmen in achse_reset.spines.values():
    rahmen.set_color("#475569")


# Funktion zum Zurücksetzen der Einstellungen
def reset_einstellungen(event):

    # Ursprüngliche Wertebereiche der Slider wiederherstellen
    slider_startkapital.valmax = startkapital * 2
    slider_zinssatz.valmax = zinssatz * 2
    slider_laufzeit.valmax = laufzeit * 2

    # Sichtbare Sliderbereiche anpassen
    slider_startkapital.ax.set_xlim(0, startkapital * 2)
    slider_zinssatz.ax.set_xlim(0, zinssatz * 2)
    slider_laufzeit.ax.set_xlim(0, laufzeit * 2)

    # Automatische Aktualisierung vorübergehend deaktivieren
    slider_startkapital.eventson = False
    slider_zinssatz.eventson = False
    slider_laufzeit.eventson = False

    # Ursprüngliche Werte wiederherstellen
    slider_startkapital.set_val(startkapital)
    slider_zinssatz.set_val(zinssatz)
    slider_laufzeit.set_val(laufzeit)

    # Automatische Aktualisierung wieder aktivieren
    slider_startkapital.eventson = True
    slider_zinssatz.eventson = True
    slider_laufzeit.eventson = True

    # Diagramm, Eingabefelder, Formel und Ergebnis aktualisieren
    aktualisiere_diagramm(None)


# Reset-Knopf mit der Funktion verbinden
button_reset.on_clicked(reset_einstellungen)

plt.show()