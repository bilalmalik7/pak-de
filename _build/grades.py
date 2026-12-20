"""Generate the equivalent German and English editions of the grade worksheet."""
from pathlib import Path
import json
from html import escape
FILES = ("cgpa-to-german-grade.html", "notenrechner-pakistan.html")
def write(out, base):
    for de, path in enumerate(FILES):
        def t(en, german):
            return german if de else en
        lang = t('en','de')
        title = t("CGPA to German Grade Calculator for Pakistan | DeutschDreams","Notenrechner Pakistan – CGPA in deutsche Note umrechnen")
        desc = t("Convert a Pakistani CGPA or percentage with your university’s degree minimum. Check a target grade and see the calculation. Free, no sign-in.","Pakistanischen CGPA oder Prozentwert mit der modifizierten bayerischen Formel umrechnen. Mindestnote für den Abschluss einsetzen und Zielnote prüfen.")
        url = base+'/'+path
        schema = {'@context':'https://schema.org','@type':'WebApplication','name':title,'url':url,'inLanguage':lang,'applicationCategory':'EducationalApplication','operatingSystem':'Any','offers':{'@type':'Offer','price':'0','priceCurrency':'EUR'}}
        page=f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{base}/{FILES[0]}">
<link rel="alternate" hreflang="de" href="{base}/{FILES[1]}">
<link rel="alternate" hreflang="x-default" href="{base}/{FILES[0]}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{base}/assets/img/og-image.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="{t('en_PK','de_DE')}">
<meta name="theme-color" content="#12273c">
<link rel="icon" href="favicon.svg">
<link rel="stylesheet" href="assets/css/grades.css">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
<script defer src="assets/js/grades.js"></script>
<script defer src="assets/js/analytics-consent.js"></script>
</head>
<body>
<header><nav><a class="word" href="/"><span>Deutsch</span>Dreams</a>
<a href="{FILES[1-de]}" lang="{t('de','en')}" hreflang="{t('de','en')}">{t('Deutsch','English')} ↗</a></nav></header>
<main>
<section class="intro">
<p class="kicker">{t('Pakistan · Study in Germany','Pakistan · Studium in Deutschland')}</p>
<h1>{t('CGPA to German grade calculator','Pakistanischer CGPA in deutschen Noten')}</h1>
<p>{t('Use the minimum for your whole degree. The pass mark for one module may give you a different result.','Verwende die Mindestnote für deinen gesamten Abschluss. Die Bestehensgrenze eines einzelnen Moduls kann das Ergebnis verfälschen.')}</p>
</section>
<div class="sheet">
<form id="calc" novalidate>
<h2>{t('Your grading scale','Deine Notenskala')}</h2>
<p class="note">{t('Enter your own values or load an example.','Gib deine Werte ein oder lade ein Beispiel.')}</p>
<div class="examples"><button type="button" data-load="4">{t('Example','Beispiel')} · CGPA</button>
<button type="button" data-load="100">{t('Example','Beispiel')} · %</button></div>
<div class="pair">
<label>{t('Highest possible','Höchstwert')}<input id="best" required inputmode="decimal" placeholder="4.00" maxlength="9"></label>
<label>{t('Degree minimum','Abschlussminimum')}<input id="pass" required inputmode="decimal" placeholder="2.00" maxlength="9"></label>
<label>{t('Your result','Dein Ergebnis')}<input id="earned" required inputmode="decimal" placeholder="3.20" maxlength="9"></label>
<label>{t('Target (optional)','Ziel (optional)')}<input id="target" inputmode="decimal" placeholder="{t('e.g. 2.50','z. B. 2,50')}" maxlength="9"></label>
</div>
<p class="note">{t('Use one scale throughout. Enter the target as a German grade from 1 to 4.','Bleib bei einer Ausgangsskala. Gib das Ziel als deutsche Note von 1 bis 4 an.')}</p>
<button class="submit" type="submit">{t('Calculate grade','Note berechnen')} →</button>
<button type="reset">{t('Clear','Löschen')}</button>
<noscript>{t('Enable JavaScript or use the worked example below.','Aktiviere JavaScript oder nutze das Rechenbeispiel unten.')}</noscript>
</form>
<section id="answer" tabindex="-1" aria-live="polite" aria-atomic="true">
<p class="kicker" id="status">{t('German grade estimate','Geschätzte deutsche Note')}</p>
<div id="number">—</div>
<div class="track"><span id="pin" hidden></span></div>
<div class="ends"><span>1 · {t('Best','Bestnote')}</span><span>4 · {t('Pass','Bestanden')}</span></div>
<p id="work">{t('Your calculation will appear here. All values stay in this tab.','Hier erscheint dein Rechenweg. Alle Werte bleiben in diesem Tab.')}</p>
<p id="goal"></p>
<button id="print" hidden>{t('Print or save PDF','Drucken oder PDF sichern')}</button>
</section>
</div>
<article>
<h2>{t('Which minimum should I enter?','Welche Mindestnote ist richtig?')}</h2>
<p>{t('Check the grading key on your transcript or the regulations for your degree and graduation year. For Pakistani bachelor’s degrees, uni-assist asks for the threshold for awarding the degree. If you only see a course pass mark, ask the examination office for written confirmation.','Prüfe die Rückseite deiner Notenübersicht oder die für deinen Jahrgang geltende Prüfungsordnung. Bei Bachelorabschlüssen aus Pakistan verlangt uni-assist die Mindestnote für den Erwerb des Abschlusses. Wenn du nur die Modulgrenze findest, bitte das Prüfungsamt um eine schriftliche Bestätigung.')}</p>
<details><summary>{t('Email template for your university','Englische Anfrage an dein Prüfungsamt')}</summary>
<p lang="en">Dear Examinations Office, could you confirm the highest attainable grade and the minimum cumulative grade required for the award of my [degree] in [graduation year]? My German university application requires the degree-level scale. Please provide the relevant regulation or an official statement. Thank you.</p></details>
<h2>{t('What does a 3.2 CGPA mean in Germany?','Was entspricht einem CGPA von 3,2?')}</h2>
<p>{t('With 4.0 as the best possible result and 2.0 as the degree minimum, a 3.2 converts to 2.2 under the modified Bavarian formula. Change the minimum to 2.5 and the same CGPA converts to 2.6. Both are examples.','Bei einem Höchstwert von 4,0 und einem Abschlussminimum von 2,0 ergibt ein CGPA von 3,2 nach der modifizierten bayerischen Formel die Note 2,2. Bei einer Mindestnote von 2,5 ergibt derselbe CGPA die Note 2,6. Beide Skalen sind Beispiele.')}</p>
<div class="math">{t('1 + 3 × (4.0 − 3.2) ÷ (4.0 − 2.0) = 2.2','1 + 3 × (4,0 − 3,2) ÷ (4,0 − 2,0) = 2,2')}</div>
<p>{t('For a German target of 2.5 on the first scale, you would need a CGPA of at least 3.0. The comparison uses the unrounded estimate. This tool assumes higher scores are better on your original scale.','Für die deutsche Zielnote 2,5 brauchst du bei der ersten Skala mindestens einen CGPA von 3,0. Der Vergleich nutzt den ungerundeten Wert. Das Tool setzt voraus, dass auf deiner Ausgangsskala höhere Werte besser sind.')}</p>
<h2>{t('Before you shortlist a course','Vor der Bewerbung')}</h2>
<p>{t('Your university or evaluator determines the official grade and rounding method. Check the programme’s required subjects, credits and language evidence separately. A grade estimate alone cannot establish eligibility.','Die Hochschule oder Prüfstelle entscheidet über Umrechnung und Rundung. Prüfe zusätzlich Fachvoraussetzungen, Leistungspunkte und Sprachnachweise. Die errechnete Note allein sagt nichts über deine Zulassung aus.')}</p>
<p><a href="programme-finder.html#shortlist">{t('Compare two master’s programmes','Zwei Masterstudiengänge vergleichen (Englisch)')}</a> · <a href="profile-analyzer.html">{t('Check your full profile','Profil prüfen (Englisch)')}</a></p>
<p><a href="student-video-library.html#cgpa">{t('Watch our CGPA conversion video','Unser Video zur CGPA-Umrechnung ansehen (Englisch)')}</a> {t('to see why the degree minimum matters.','– Warum das Abschlussminimum wichtig ist.')}</p>
<h2>{t('Official references','Offizielle Quellen')}</h2>
<ul>
<li><a href="https://www.uni-assist.de/{t('en/tools/info-country-by-country/details-country','tools/laenderhinweise/laenderdetails')}/country/pk/">uni-assist · {t('Documents for Pakistan','Dokumente aus Pakistan')}</a></li>
<li><a href="https://www.tum.de/en/studies/application/application-info-portal/grade-conversion-formula-for-grades-earned-outside-germany">TU München · {t('Modified Bavarian formula','Modifizierte bayerische Formel (Englisch)')}</a></li>
</ul>
</article>
</main>
<footer>DeutschDreams · {t('Independent planning tool','Unabhängige Orientierungshilfe')} · <a href="contact.html">{t('Contact','Kontakt')}</a><p>{t('Online counselling','Online-Beratung')} · <a href="https://wa.me/4915563342092">WhatsApp</a> · <a href="links.html">{t('Contact &amp; social links','Kontakt &amp; soziale Medien')}</a> · <a href="student-video-library.html">{t('Student videos','Videos für Studierende')}</a></p></footer>
</body></html>
"""
        Path(out,path).write_text(page, encoding="utf-8")
