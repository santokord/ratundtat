"""Inhalte der Website Rat & Tat EDV Service (übernommen von der Google-Site, Stand 30.11.2026)."""

SITE = {
    "name": "Rat & Tat EDV Service",
    "short": "Rat & Tat",
    "owner": "Shahriar Kordian",
    "street": "Jakobistraße 42",
    "zip": "30163",
    "city": "Hannover",
    "district": "List",
    "phone": "0511 3400266",
    "phone_tel": "+495113400266",
    "mobile": "0178 7142143",
    "mobile_tel": "+491787142143",
    "email": "info@ratundtat-hannover.de",
    "lat": 52.390802,
    "lon": 9.743436,
    # Endgültige Adresse (für canonical, Sitemap, strukturierte Daten).
    "base_url": "https://www.ratundtat-hannover.de",
    "years": "über 19 Jahre",
}

# Öffnungszeiten (laut Google-Unternehmensprofil, Stand 30.11.2026)
HOURS = [
    ("Mo–Fr", "09:00–13:00 und 15:00–18:00 Uhr"),
    ("Samstag", "10:00–13:30 Uhr"),
    ("Sonntag", "geschlossen"),
]
HOURS_LD = [
    (["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "09:00", "13:00"),
    (["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "15:00", "18:00"),
    (["Saturday"], "10:00", "13:30"),
]
ANFAHRT = "In der List und der Oststadt kommen wir ohne Anfahrtskosten zu Ihnen. In allen anderen Stadtteilen und im Umland berechnen wir eine Anfahrtspauschale."

NAV = [
    ("/", "Start"),
    ("/leistungen/", "Leistungen"),
    ("/bewertungen/", "Bewertungen"),
    ("/ueber-mich/", "Über mich"),
    ("/kontakt/", "Kontakt"),
]

# Ausführliche Leistungsblöcke der Startseite
SERVICE_BLOCKS = [
    ("os", "Betriebssystem­installation", [
        "Sinnvolle Festplattenpartitionierung",
        "Betriebssystem-Installation und Treiber",
        "Aktivierung und automatische Windows-Updates",
        "Optimierung der Einstellungen und des Autostarts",
        "Installation gängiger Programme für den Start, z. B. Chrome, Firefox, 7-Zip",
    ], "/windows-neu-installieren-hannover/"),
    ("printer", "Drucker-Einrichtung", [
        "Drucker, Scanner oder Fax bei Ihnen zuhause oder im Büro",
        "Per Kabel oder WLAN",
        "Installation von Treibern und Programmen",
        "Funktionsprüfung und Einweisung",
    ], "/drucker-einrichten-hannover/"),
    ("fan", "Notebook-Innenreinigung", [
        "Laptop oder PC wird in Einzelteile zerlegt",
        "Aktive und passive Kühler und Lüfter werden gereinigt",
        "Wärmeleitpaste wird erneuert",
        "Tastatur und Display werden gesäubert",
    ], None),
    ("wifi", "DSL-, Glasfaser- und WLAN-Einrichtung", [
        "Installation von DSL-, Glasfaser- oder Kabel-Routern",
        "Sichere und leistungsfähige Router-Konfiguration",
        "Einrichtung von WLAN, Fax und Telefonie",
        "Übergabe von Passwort und Dokumentation",
    ], "/wlan-probleme-hannover/"),
    ("mail", "E-Mail-Einrichtung", [
        "Registrierung beim E-Mail-Anbieter",
        "Mailempfang auf PC, Smartphone und Tablet",
        "Übergabe von Passwort und Dokumentation",
    ], None),
    ("screen", "Display-Reparatur und -Tausch", [
        "Defektes oder gebrochenes Notebook-Display wird fachgerecht ausgebaut und ersetzt",
        "Auch Tastaturtausch bei Notebooks",
        "Neu verkabelt und auf Funktion geprüft",
        "Den Preis für Ersatzteile nennen wir Ihnen vorab",
    ], "/laptop-reparatur-hannover/"),
    ("move", "Systemübernahme", [
        "Programme vom alten auf den neuen Computer (Softwarekompatibilität vorausgesetzt)",
        "Übertragung aller eigenen Dateien",
        "Datenübernahme von Windows zu Windows",
    ], None),
    ("backup", "Datenrettung und Datensicherung", [
        "Datenrettung nach Systemabsturz oder bei versehentlich gelöschten Daten",
        "Von Festplatten, SSDs, USB-Sticks, Speicherkarten und NAS",
        "Sicherung aller sensiblen persönlichen Daten auf ein externes Medium",
        "Beratung zu geeigneter Hard- und Software für die Sicherung",
    ], "/datenrettung-hannover/"),
    ("shield", "Virenentfernung", [
        "Virenbeseitigung mit drei verschiedenen Antiviren-Programmen",
        "Beseitigung von Adware, Malware, Fake-Software und Co.",
        "Beratung zur passenden Antiviren-Software",
    ], "/viren-entfernen-hannover/"),
    ("tools", "Computer-Aufbauservice", [
        "Austausch oder Erweiterung des vorhandenen Systems",
        "Netzteile, Gehäuse, Grafik- und Soundkarten, Laufwerke (SSD, HDD, DVD, BD), Kühler, Mainboards, Tastaturen, Displays, DC-Buchsen, USB-Anschlüsse, Lautsprecher",
        "Abholung, Reparatur und Lieferung mit Aufstellen, Anschließen und Einweisung",
    ], "/pc-reparatur-hannover/"),
]

PRICE_GROUPS = [
    ("Einrichtung & Installation", [
        "Betriebssysteminstallation", "Computer-Aufbauservice", "Datenübernahme",
        "E-Mail und Kalender einrichten", "Festplatte klonen", "Geräteeinweisung",
        "Neugeräteeinrichtung", "Software-Installation", "Systemübernahme", "Virenschutz",
        "Virenentfernung", "WLAN-Lautsprecher und -Kamera",
    ]),
    ("Einbau & Erweiterung", ["Austausch Netzteil PC", "Einbau von Hardware-Komponenten", "Speicheraufrüstung"]),
    ("Sichern & Schützen", ["Backup auf externen Datenträger", "Datensicherung", "Datenrettung"]),
    ("Reparatur & Wartung", [
        "Displaytausch Notebook", "Fehleranalyse", "Kostenvoranschlag für Versicherungen",
        "Notebook-Innenreinigung", "Tastaturtausch Notebook", "Systemprüfung PC & Notebook",
    ]),
    ("Services für Ihr Zuhause", [
        "Smartphone, Tablet und iPad", "Start-Service Android/iOS", "Umstellung auf IP-Telefonie",
        "Webcam-Einrichtung", "DSL-/Glasfaser-/WLAN-Einrichtung", "Drucker-/Scanner-Einrichtung",
    ]),
]

# Leistungsseiten (eigene URL je Suchbegriff)
SERVICE_PAGES = [
    {
        "slug": "pc-reparatur-hannover", "icon": "tools", "nav": "PC-Reparatur",
        "title": "PC-Reparatur Hannover – schnell und zuverlässig | Rat & Tat",
        "desc": "PC startet nicht, ist langsam oder stürzt ab? PC-Reparatur in Hannover-List für Privat und Unternehmen: Diagnose, Hardwaretausch, Aufrüstung. Tel. 0511 3400266.",
        "h1": "PC-Reparatur in Hannover",
        "lead": "Ihr Computer startet nicht mehr, arbeitet extrem langsam oder zeigt Fehlermeldungen an? Wir bieten schnelle und zuverlässige PC-Reparatur in Hannover für Privatpersonen und Unternehmen.",
        "sections": [
            ("Unsere Leistungen", ["Diagnose und Fehleranalyse", "Austausch defekter Hardware", "Behebung von Systemabstürzen",
                                   "Aufrüstung von Arbeitsspeicher und Festplatten", "Reparatur von Netzteilen und Mainboards",
                                   "Software- und Treiberprobleme lösen"]),
        ],
        "text": [
            ("Warum wir?", "Mit langjähriger Erfahrung reparieren wir Desktop-PCs aller Hersteller schnell und professionell. Viele Probleme können bereits innerhalb kurzer Zeit behoben werden."),
            ("PC-Reparatur in Hannover und Umgebung", "Wir unterstützen Kunden in Hannover, Linden, List, Bothfeld, Misburg, Laatzen, Garbsen und weiteren Stadtteilen der Region."),
        ],
        "cta": "Jetzt Termin vereinbaren und Ihren PC wieder einsatzbereit machen.",
    },
    {
        "slug": "laptop-reparatur-hannover", "icon": "screen", "nav": "Laptop- & Displayreparatur",
        "title": "Laptop- & Display-Reparatur Hannover – Displaytausch, Akku, Tastatur | Rat & Tat",
        "desc": "Laptop-Reparatur in Hannover für alle Hersteller: Displaybruch, Tastatur, Akku, Ladebuchse, Überhitzung, Wasserschaden. Transparente Kosten. Tel. 0511 3400266.",
        "h1": "Laptop- und Display-Reparatur in Hannover",
        "lead": "Ein defekter Laptop kann den Alltag erheblich beeinträchtigen. Wir kümmern uns um Reparaturen aller bekannten Hersteller und Modelle – schnell und zuverlässig.",
        "sections": [
            ("Häufige Laptop-Probleme", ["Displaybruch und Displaytausch", "Defekte Tastatur", "Akku-Probleme", "Überhitzung",
                                         "Ladebuchsen-Reparatur", "Langsame Leistung", "Wasserschäden"]),
        ],
        "text": [
            ("Fachgerechte Reparatur", "Nach einer gründlichen Diagnose erhalten Sie eine transparente Einschätzung der notwendigen Reparaturen und Kosten."),
            ("Laptop-Service in Hannover", "Ob Privatkunde, Student oder Unternehmen – wir helfen schnell und kompetent bei allen Laptop-Problemen."),
        ],
        "cta": "Kontaktieren Sie uns für eine professionelle Laptop-Reparatur in Hannover.",
    },
    {
        "slug": "viren-entfernen-hannover", "icon": "shield", "nav": "Viren entfernen",
        "title": "Viren entfernen lassen in Hannover – Malware & Trojaner | Rat & Tat",
        "desc": "Pop-ups, Browser-Umleitungen, langsamer PC? Wir entfernen Viren, Trojaner, Spyware und Malware in Hannover und sichern Ihr System ab. Tel. 0511 3400266.",
        "h1": "Viren entfernen lassen in Hannover",
        "lead": "Ihr Computer verhält sich ungewöhnlich, zeigt Werbung an oder arbeitet extrem langsam? Möglicherweise liegt ein Viren- oder Malwarebefall vor.",
        "sections": [
            ("Anzeichen für Schadsoftware", ["Pop-ups und Werbung", "Langsame Systemleistung", "Unbekannte Programme",
                                             "Browser-Umleitungen", "Sicherheitswarnungen", "Verdächtige Aktivitäten"]),
            ("Unsere Leistungen", ["Virenentfernung", "Malware-Beseitigung", "Trojaner- und Spyware-Entfernung",
                                   "Sicherheitsprüfung", "Systembereinigung", "Installation von Schutzsoftware"]),
        ],
        "text": [
            ("Computer-Sicherheit verbessern", "Nach der Entfernung der Schadsoftware sichern wir Ihr System gegen zukünftige Bedrohungen ab."),
        ],
        "cta": "Lassen Sie Viren und Malware in Hannover professionell entfernen.",
    },
    {
        "slug": "datenrettung-hannover", "icon": "backup", "nav": "Datenrettung",
        "title": "Datenrettung Hannover – Festplatte, SSD, USB-Stick | Rat & Tat",
        "desc": "Daten gelöscht oder Festplatte defekt? Datenrettung in Hannover für HDD, SSD, USB-Sticks, Speicherkarten und NAS. Erst Diagnose, dann klare Aussage. Tel. 0511 3400266.",
        "h1": "Datenrettung in Hannover",
        "lead": "Versehentlich gelöschte Dateien, defekte Festplatten oder beschädigte Speichermedien? Wir helfen bei der Wiederherstellung Ihrer wichtigen Daten.",
        "sections": [
            ("Datenrettung für", ["Festplatten (HDD)", "SSDs", "USB-Sticks", "Speicherkarten", "Externe Festplatten", "NAS-Systeme"]),
            ("Häufige Ursachen", ["Defekte Datenträger", "Formatierung", "Gelöschte Dateien", "Virenbefall", "Systemabstürze"]),
        ],
        "text": [
            ("Schnelle Analyse", "Nach einer ersten Diagnose informieren wir Sie über die Erfolgsaussichten und die möglichen Wiederherstellungsoptionen."),
        ],
        "cta": "Kontaktieren Sie uns für eine professionelle Datenrettung in Hannover.",
    },
    {
        "slug": "windows-neu-installieren-hannover", "icon": "os", "nav": "Windows neu installieren",
        "title": "Windows neu installieren lassen in Hannover | Rat & Tat",
        "desc": "Windows 10 oder 11 sauber neu installieren lassen – mit Datensicherung, Treibern, Programmen und E-Mail-Einrichtung. Vor Ort in Hannover. Tel. 0511 3400266.",
        "h1": "Windows neu installieren in Hannover",
        "lead": "Ein langsames oder fehlerhaftes System kann durch eine saubere Neuinstallation deutlich verbessert werden.",
        "sections": [
            ("Vorteile einer Neuinstallation", ["Höhere Geschwindigkeit", "Entfernung von Softwarefehlern", "Beseitigung von Systemproblemen",
                                                "Aktuelle Treiber und Updates", "Optimale Stabilität"]),
            ("Unser Service", ["Datensicherung vor der Installation", "Installation von Windows 10 oder Windows 11", "Einrichtung von Programmen",
                               "E-Mail-Konfiguration", "Treiberinstallation", "Sicherheitsoptimierung"]),
        ],
        "text": [
            ("Professionelle Windows-Installation", "Wir sorgen dafür, dass Ihr Computer nach der Neuinstallation sofort wieder einsatzbereit ist."),
        ],
        "cta": "Jetzt Windows professionell neu installieren lassen.",
    },
    {
        "slug": "drucker-einrichten-hannover", "icon": "printer", "nav": "Drucker einrichten",
        "title": "Drucker einrichten lassen in Hannover – WLAN & Netzwerk | Rat & Tat",
        "desc": "Drucker wird nicht erkannt oder verbindet sich nicht mit dem WLAN? Wir richten Drucker und Scanner aller Hersteller in Hannover ein – zuhause und im Büro.",
        "h1": "Drucker einrichten lassen in Hannover",
        "lead": "Ihr Drucker wird nicht erkannt oder lässt sich nicht mit dem WLAN verbinden? Wir übernehmen die professionelle Einrichtung und Konfiguration.",
        "sections": [
            ("Unsere Leistungen", ["Druckerinstallation", "WLAN-Drucker einrichten", "Netzwerkdrucker konfigurieren",
                                   "Treiber installieren", "Scanfunktionen einrichten", "Fehlerbehebung bei Druckproblemen"]),
        ],
        "text": [
            ("Herstellerunabhängiger Service", "Wir unterstützen Geräte von HP, Canon, Epson, Brother, Samsung und vielen weiteren Herstellern."),
            ("Vor-Ort-Service in Hannover", "Wir richten Ihren Drucker direkt bei Ihnen zuhause oder im Unternehmen ein."),
        ],
        "cta": "Schnelle Hilfe bei Druckerproblemen in Hannover.",
    },
    {
        "slug": "wlan-probleme-hannover", "icon": "wifi", "nav": "WLAN-Probleme",
        "title": "WLAN-Probleme & Glasfaser-Einrichtung in Hannover | Rat & Tat",
        "desc": "Glasfaser- oder DSL-Router einrichten, langsames Internet, Verbindungsabbrüche, schwaches WLAN? Wir prüfen Router und Netzwerk vor Ort in Hannover. Tel. 0511 3400266.",
        "h1": "WLAN-Probleme in Hannover schnell beheben lassen",
        "lead": "Langsames Internet, Verbindungsabbrüche oder schlechte WLAN-Abdeckung? Wir analysieren die Ursache und sorgen für eine stabile Verbindung.",
        "sections": [
            ("Typische WLAN-Probleme", ["Glasfaser- oder DSL-Anschluss einrichten", "Schwaches Signal", "Verbindungsabbrüche", "Langsame Geschwindigkeit",
                                        "Router-Probleme", "Zu geringe WLAN-Reichweite", "Netzwerkfehler"]),
        ],
        "text": [
            ("Unser WLAN-Service", "Wir richten Ihren Glasfaser-, DSL- oder Kabelanschluss samt Router ein, prüfen Router, Netzwerkeinstellungen und die gesamte WLAN-Infrastruktur vor Ort und finden die optimale Lösung."),
            ("WLAN-Hilfe für Privat und Gewerbe", "Von kleinen Wohnungen bis zu großen Büroflächen sorgen wir für ein zuverlässiges WLAN-Netzwerk in Hannover."),
        ],
        "cta": "Vereinbaren Sie jetzt einen Termin zur WLAN-Optimierung.",
    },
]

PROBLEMS = ["Computer startet nicht mehr", "Fehlermeldungen oder Abstürze", "Langsame Systemleistung", "Verbindungsprobleme",
            "Hardwaredefekte", "Softwarefehler", "Datenverlust oder Sicherheitsprobleme"]
SOLUTION = ["Professionelle Fehlerdiagnose", "Schnelle Reparatur und Einrichtung", "Datensicherung", "Sicherheitsprüfung",
            "Softwareinstallation", "Optimierung der Systemleistung", "Beratung zur zukünftigen Vermeidung von Problemen"]
WHY = ["Schnelle Terminvergabe", "Verständliche Beratung ohne Fachchinesisch", "Vor-Ort-Service in Hannover",
       "Fernwartung möglich", "Faire und transparente Preise", "Langjährige Erfahrung im IT-Service"]
STEPS = [
    ("Kontaktaufnahme", "Sie schildern uns Ihr Problem telefonisch oder per E-Mail."),
    ("Analyse", "Wir prüfen die Ursache und besprechen die möglichen Lösungen."),
    ("Durchführung", "Die Reparatur oder Einrichtung erfolgt vor Ort oder per Fernzugriff."),
    ("Abschluss", "Sie erhalten ein funktionierendes System und auf Wunsch Empfehlungen zur zukünftigen Absicherung."),
]
FAQ = [
    ("Wie schnell ist ein Termin möglich?", "In vielen Fällen können wir kurzfristig helfen. Eine in Auftrag gegebene PC-Reparatur ist spätestens am folgenden Werktag abgeschlossen."),
    ("Kommen Sie auch vor Ort?", "Ja, wir bieten Vor-Ort-Service im gesamten Stadtgebiet Hannover und Umgebung."),
    ("Ist auch Fernwartung möglich?", "Ja. Viele Probleme lassen sich schnell und kostengünstig per Fernwartung lösen."),
    ("Wo finde ich Rat & Tat in Hannover?", f"In der {SITE['street']}, {SITE['zip']} {SITE['city']}-{SITE['district']}. Geöffnet Mo–Fr 09:00–13:00 und 15:00–18:00 Uhr, Sa 10:00–13:30 Uhr. Telefon {SITE['phone']}."),
    ("Welche Geräte reparieren Sie?", "PCs und Laptops aller Hersteller, außerdem Smartphones und Tablets, Drucker, Scanner und Router. Dazu kommen Einrichtung, Datensicherung und Datenrettung."),
    ("Können Sie Daten von einer defekten Festplatte retten?", "Ja, wir retten Daten von Festplatten (HDD), SSDs, USB-Sticks, Speicherkarten, externen Festplatten und NAS-Systemen. Nach einer ersten Diagnose sagen wir Ihnen, wie die Erfolgsaussichten sind."),
    ("In welchen Stadtteilen sind Sie im Einsatz?", "In ganz Hannover, zum Beispiel List, Oststadt, Linden, Bothfeld, Misburg und Vahrenwald, sowie in Laatzen, Garbsen und weiteren Orten der Region. Viele Probleme lösen wir auch per Fernwartung."),
    ("Kostet die Anfahrt extra?", ANFAHRT),
    ("Helfen Sie auch Unternehmen?", "Ja. Für Schulen, Praxen, Kanzleien und Büros übernehmen wir Beratung zu Hard- und Software, Anschaffung, Installation und laufende Betreuung."),
]

# Google-Rezensionen (Namen gekürzt, Datum auf Monat gerundet)
REVIEWS = [
    ("Julia H.", "Nov. 2026", "Der Retter in Not. Was für ein Glück, dass diese kleinen Perlen noch gibt, wo man mit einem echten Menschen in einem Fachladen sprechen kann und nicht mit einem Verkäufer bei Mediamarkt verzweifeln muss in der Hotlineschleife.... Wenn ich am Ende der Fahnenstange mit meinem Wissen ankomme oder der Drucker seiner konträren Natur wieder mal nachkommt und mich in den Wahnsinn treibt, dann ist es fantastisch einfach mit dem Fahrrad um die Ecke in die List fahren zu können und schnell geholfen zu bekommen. Ehrlich, fair, lustig und kompetent. Ob Hardware oder Software, hier ist man gut aufgehoben.\nNiemand muss sich hier Sorgen machen, dass er etwas aufgequatscht bekommt oder unfreundlich behandelt wird. Es ist immer entspannt bei Rat und Tat - auch wenn man natürlich oft maximal genervt von der Elektronik oder besorgt auftaucht. Shariar holt jeden auf seinem Wissensstand ab, testet und erklärt gewissenhaft und ist auch ehrlich, wenn etwas keinen Wert mehr hat in der Reperatur und kann auch beim Neukauf von Geräten gute Beratung leisten. Er ist entgegenkommend mit schneller Terminvergabe und flexiblen Bring- und Abholzeiten, die sich an der Realität der arbeitenden Bevölkerung orientiert. Ich war immer komplett zufrieden.\nUnd seine Fensterdekoration mit immer wechselnden Songlyriks, mit denen er gute Laune und Ohrwürmer nur beim vorbeifahren erzeugt, sind fantastisch. 10/10."),
    ("JERICHO Media Team", "Nov. 2026", "Wir können Rat & Tat wirklich von Herzen empfehlen.\nWir hatten ein großes Problem: wichtige Videodaten waren plötzlich verloren und wir waren ehrlich gesagt ziemlich verzweifelt. Kordian hat sich sofort Zeit genommen, unglaublich schnell geantwortet und sogar extra Termine verschoben, um uns zu helfen. Allein dieser Einsatz ist heutzutage absolut außergewöhnlich...wo findet man sowas noch?\nGerade weil man oft ewig auf Rückmeldungen warten muss, war dieser Service für uns etwas Besonderes. Man merkt sofort, dass hier jemand mit echter Leidenschaft arbeitet und Menschen wirklich helfen möchte.\nDeshalb ganz klar: 5 Sterne und eine absolute Empfehlung. Vielen Dank nochmal für alles 🙂"),
    ("Vendone N.", "Nov. 2026", "Mir wurde wirklich super kompetent weitergeholfen! Sehr hilfsbereit und man kann hier ohne Sorgen seine Anliegen anvertrauen"),
    ("Thomas F.", "Okt. 2026", "Ich wohne in der direkten Nachbarschaft von Rat & Tat. Hatte Probleme mit dem Handy. Habe ihn mittlerweile 2x aufgesucht und jedesmal konnte er mir mit seiner Kompetenz schnell und professionell helfen. Dankeschön dafür. Und preislich auch sehr angenehm. Komme immer gerne wieder."),
    ("Kilian L.", "Okt. 2026", "Schneller und sehr freundlicher Service. Absolut zu empfehlen!"),
    ("Coco", "Aug. 2026", "Ich bin wirklich begeistert von dieser PC-Werkstatt! Vom ersten Kontakt an lief alles super freundlich, unkompliziert und professionell ab. Mein Problem wurde schnell erkannt und noch schneller behoben. Besonders beeindruckt hat mich, wie zügig alles erledigt wurde.\nDie Kommunikation war klar und verständlich, mir wurde alles genau erklärt, ohne Fachchinesisch. Man merkt sofort, dass hier mit Erfahrung und Leidenschaft gearbeitet wird. Preislich absolut fair und transparent.\nIch kann diese Werkstatt uneingeschränkt weiterempfehlen und komme bei Bedarf definitiv wieder. Vielen Dank für die schnelle und kompetente Hilfe!"),
    ("Ahmad B.", "Juli 2026", "Perfect service and kind person"),
    ("Sandra L.", "Juli 2026", "Mein Computer ließ sich von heute auf morgen nicht mehr starten und ich hatte Angst um meine wichtigen Dokumente und Fotos. Der Service war sehr schnell. Der Fehler wurde gefunden und alle Daten wurden gerettet. Die Server arbeiten wurden ebenfalls schnell ausgeführt, und wir konnten die Serververbindungen nutzen. Besonders die freundliche Kommunikation hat mich überzeugt. Sehr zu empfehlen!"),
    ("Justlini", "Juli 2026", "Sehr guter Service und ich bin mehr als zufrieden!! 😁"),
    ("Volker R.", "Juni 2026", "Ich hatte kaum noch Hoffnung, dass mein Smartphone wieder funktioniert. Herr Kordian hat es wiederbelebt. Alle Daten sind gerettet. Tausend Dank. Er wird fortan meine Ansprechperson Nr. 1."),
    ("E. M.", "März 2026", "Der EDV Service Rat und Tat hält ein, was er verspricht. Herr Kordians Service hat im Hinblick auf mehrere Aspekte einwandfrei überzeugt. Ich brachte mein ThinkPad aufgrund eines defekten Bildschirms zu ihm. Er machte einen fairen Preisvorschlag und versprach, den Bildschirm innerhalb von maximal einer Woche zu reparieren. Dieses Versprechen wurde eingehalten. Der neue Bildschirm funktioniert einwandfrei. Zwischendurch wurde ich weiterhin durch Herrn Kordian zuverlässig über eine mögliche Lieferverzögerung des Ersatzbildschirms informiert."),
    ("Sibylle K.", "März 2026", "Guter Laden mit super Beratung und guten Lösungen. Sehr zu empfehlen!"),
    ("S. F.", "Dez. 2025", "Herr Kordian leistet hervorragende Arbeit. Zuverlässig, pünktlich, fachlich top. Ich habe ihn schon mehrfach wegen verschiedener Probleme mit meinem Notebook kontaktiert und war jedes Mal absolut zufrieden mit seiner Arbeit und kann ihn wirklich jederzeit uneingeschränkt weiterempfehlen. Super, dass es so jemanden wie Sie in der List gibt, Herr Kordian, vielen lieben Dank für die schnelle Hilfe!"),
    ("Jürgen H.", "Mai 2025", "Danke für die schnelle Hilfe! Nette Erfahrung!"),
    ("Bernd G.", "Mai 2025", "Sehr. Kompetent, freundlich, zuverlässig, schwatzt nix auf, gutes Preis-Leistungsverhältnis. Klasse."),
    ("Ruben S.", "Mai 2025", "Herr Kordian ist ein sehr höflicher und kompetenter Mensch der mir schnell und ohne Dinge zu verkaufen meinen PC wieder flott gekriegt hat, ich kann nur wärmstens empfehlen bei ihm mit technischen Problemen vorstellig zu werden, nochmals vielen Dank an sie! Wenn ich nochmal einen Fachmann brauche gehe ich nur noch zu ihnen."),
    ("Anika A.", "März 2025", "Ein Teil vom Netzkabel war abgebrochen und steckte in der Aufladebuchse meines Laptops. Innerhalb von 24 Std. (ohne Termin) wurde der Fehler beseitigt. Vielen Dank für die schnelle, sehr nette und kompetente Beratung/Hilfe."),
    ("Sascha L.", "Nov. 2024", "Defekte Grafikkarte wurde innerhalb von 24 Stunden als Problemursache diagnostiziert und ersetzt. Super Service! Schnell, flexibel, zuverlässig und ein tolles Preis-/Leistungsverhältnis. Absolut empfehlenswert!"),
    ("Emil M.", "Sep. 2024", "Sehr sympathisch und hilfreich. Sehr zu empfehlen ;)"),
]
# Auszüge für die Startseite (Index, gekürzter Text)
REVIEW_TEASERS = [
    (0, "Ehrlich, fair, lustig und kompetent. Ob Hardware oder Software, hier ist man gut aufgehoben."),
    (10, "Er machte einen fairen Preisvorschlag und versprach, den Bildschirm innerhalb von maximal einer Woche zu reparieren. Dieses Versprechen wurde eingehalten."),
    (17, "Defekte Grafikkarte wurde innerhalb von 24 Stunden als Problemursache diagnostiziert und ersetzt. Super Service!"),
]

# Reihenfolge nach Schwerpunkten: Datenrettung und Display-Reparatur zuerst
_BLOCK_ORDER = ["backup", "screen", "tools", "shield", "os", "wifi", "printer", "fan", "move", "mail"]
SERVICE_BLOCKS.sort(key=lambda b: _BLOCK_ORDER.index(b[0]))
FEATURED_BLOCKS = {"backup", "screen"}
_PAGE_ORDER = ["datenrettung-hannover", "laptop-reparatur-hannover", "pc-reparatur-hannover", "viren-entfernen-hannover",
               "windows-neu-installieren-hannover", "wlan-probleme-hannover", "drucker-einrichten-hannover"]
SERVICE_PAGES.sort(key=lambda p: _PAGE_ORDER.index(p["slug"]))
