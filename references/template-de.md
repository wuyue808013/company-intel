# Deutsches Berichts-Template (Modus A · Einzelunternehmens-Report)

> Verwenden, wenn der Nutzer auf Deutsch fragt oder „in Landessprache" verlangt. Aufbau und Felder entsprechen dem chinesischen Template (`SKILL.md`). Überschriften sind fest (`scripts/scorecard.py` bewertet anhand dieser Überschriften).

```
# [Firmenname, rechtlich] · Unternehmens-Report

> Abgerufen am: YYYY-MM-DD ｜ Hauptquellen: Handelsregister / Unternehmensregister / Bundesanzeiger / StepStone / Karriere-Seite / Kununu / North Data
> Urteil: A Glaubwürdig / B Überwiegend glaubwürdig / C Fragwürdig / D Hohes Risiko (Gesamt xx/100)
> Datenvertrauen: Hoch (mehrere Quellen stimmen überein) / Mittel (teilweise Einzelquelle) / Niedrig (viele Lücken)
> Nutzerprofil: Erstsemester / Zielrolle: Embedded-Praktikum (keinen echten Namen nennen)

## 0. Fazit (Ergebnis zuerst)
- Was für ein Unternehmen: ...
- Sollte man sich bewerben: ... (nach Glaubwürdigkeitsstufe und Qualität der Stellen)
- 1–3 Punkte, die vor der Unterschrift zu klären sind: ...

## Prüfung lokaler Quellen
> Explizit angeben, ob lokale offizielle Quellen abgerufen werden konnten. Falls nicht: Grund und Auswirkung auf das Fazit nennen (siehe `references/countries.md`, Abschnitt 3).

| Lokale Quelle | Status | Erklärung (was erhalten wurde / warum nicht verfügbar / Ersatzquelle) |
|---|---|---|
| Handelsregister / Unternehmensregister | Erhalten / Teilweise / Nicht erhalten | (z. B. HRB xxx, Sitz xxx, 2026-12-25) |
| Bundesanzeiger (Jahresabschluss) | Erhalten / Teilweise / Nicht erhalten | ... |
| StepStone / Arbeitsagentur / Karriere-Seite | Erhalten / Teilweise / Nicht erhalten | ... |
| Kununu / Glassdoor DE | Erhalten / Teilweise / Nicht erhalten | ... |

## 1. Unternehmensdaten
| Feld | Inhalt | Quelle |
|---|---|---|
| Firmenname (rechtlich) | | Handelsregister, YYYY-MM-DD |
| Früherer Name / Marke | | |
| Gegründet | | |
| Stammkapital | | |
| Börsennotiert (Ticker) | (nicht börsennotiert / XETRA: XXX) | |
| Geschäftsführer / Vertretungsberechtigter | | |
| Adresse | Sitz: / Büro: | |
| Mitarbeiterzahl | (Quelle angeben: Jahresabschluss / Website / Stellenanzeige) | |

## 2. Glaubwürdigkeitsprüfung (Kern)
> Jede „Beobachtung" muss eine Quelle nennen (z. B. `86 Mitarbeiter (Quelle: Bundesanzeiger, 2026-06-30)`). Keine Quelle → „Nicht gefunden".

| Kriterium | Beobachtung | Bewertung |
|---|---|---|
| Registerkonsistenz (Name, Sitz, Geschäftsführer) | (Quelle: ..., YYYY-MM-DD) | |
| Mitarbeiterzahl vs. angegebene Größe | (Quelle: ..., YYYY-MM-DD) | |
| Stammkapital / Unternehmensalter | (Quelle: ..., YYYY-MM-DD) | |
| Adresstyp (Sitz / virtuelles Büro) | (Quelle: ..., YYYY-MM-DD) | |
| Arbeitgeber = registereintragende Gesellschaft? | (Quelle: ..., YYYY-MM-DD) | |
| Gerichtsverfahren / Behördenmaßnahmen / Insolvenz | (Quelle: ..., YYYY-MM-DD) | |
| Ruf (Überstunden, Lohnrückstände, unbezahltes Praktikum) | (Quelle: Kununu, YYYY-MM-DD) | |
| **Gesamt / Stufe** | | **xx/100 — A/B/C/D** |

**Red Flags** (jeweils mit Quelle; sonst „keine"):
- ...

**Weitere Prüfpunkte**:
- ...

## 3. Finanzierung
- Aktuelle Runde: ... (letzte Runde YYYY-MM, Investoren: ..., Quelle: ...)
- Kurze Historie: ... (wenn nicht börsennotiert und keine Daten: „keine Angaben veröffentlicht")

## 4. Beteiligungen
- Muttergesellschaft / Konzern (wesentlich): ... (Quelle: Jahresabschluss / Unternehmensregister)
- Tochtergesellschaften / Beteiligungen (wesentlich, %): ...

## 5. Offene Stellen
> Zeitraum: letzte 1–3 Monate ｜ Quellen: Karriere-Seite / StepStone / Arbeitsagentur Jobbörse / Xing ｜ Alle 3 Kategorien Pflicht ｜ Jede Stelle mit „Veröffentlicht" und „Eignung".

### Berufseinsteiger (Campus)
- Stelle 1: Ort / Gehalt / Abschluss / Veröffentlicht: YYYY-MM-DD oder „Nicht angegeben (offen am 2026-12-25)" / Quelle: ... — Aufgaben + Eignung: (1. Semester möglich? Master nötig?)

### Praktikum
- Stelle 1: ...

### Berufserfahrene
- Stelle 1: ... (für Studierende 1–2 repräsentative Stellen mit „X Jahre Erfahrung erforderlich — nicht für Absolventen")

## 6. Vorstellungsgespräch
- Allgemeine Fragen (≥ 3): Vorstellung / Warum dieses Unternehmen / Karriereplan / Rückfragen
- Fachfragen: ... (Quelle: Kununu / Erfahrungsberichte, kleine Stichprobe)

## 7. Arbeitszeiten und Benefits
- Arbeitszeiten: ... (Überstunden, mobiles Arbeiten, Gleitzeit, Urlaub)
- Benefits: ... (Krankenversicherung, Boni, Zuschüsse, Weiterbildung)
- „Angaben in der Anzeige" und „Mitarbeiterbewertungen" trennen (Hinweis „individuell unterschiedlich").

## 8. (Optional) Ihr Match / Bewerbungstipps
- Passende Keywords / Lücken / Vorschlag zur Umsortierung

## Haftungsausschluss
Recherche ausschließlich auf öffentlichen Quellen; Daten können veraltet sein. Registerdaten gelten laut Handelsregister / Unternehmensregister / Bundesanzeiger. Gehalt und Vertrag richten sich nach dem tatsächlichen Vertrag. Die Glaubwürdigkeitsnote ist eine Einschätzung anhand öffentlicher Daten, keine rechtliche Bewertung des Unternehmens.
```

## Feste Regeln

1. **Sprache**: der Frage folgen (deutsche Frage → deutscher Bericht). Bei nicht-deutscher Frage ohne Wunsch nach Landessprache: Hauptbericht in Fragesprache + „Kurzfassung in Landessprache" (10–15 Zeilen).
2. **Zahlen, URLs, Stellen-IDs nur aus tatsächlichen Suchergebnissen.** Sonst „Seitenname + Titel" mit „Quelle nicht verifiziert". Nie Links oder IDs erfinden.
3. **Datum**: `YYYY-MM-DD`; nur Monat → `YYYY-MM`; kein Datum → „Nicht angegeben (offen am YYYY-MM-DD)".
4. **Alle 3 Kategorien (Berufseinsteiger / Praktikum / Berufserfahrene) müssen vorkommen.** Leer → „Keine aktuellen Stellen gefunden (geprüft: ...)".
5. **Jede Stelle braucht „Eignung"** (Fachsemester, Abschluss, Berufserfahrung, Arbeitserlaubnis/Visum). „Nicht geeignet" ist auch eine Antwort.
6. **Allgemeine Fragen ≥ 3** auch bei dünner Datenlage.
7. **Keinen echten Namen des Nutzers nennen.**
8. **Lokale Quellen bevorzugen** (Handelsregister, Unternehmensregister, Bundesanzeiger, StepStone, Arbeitsagentur, Kununu, North Data). Falls nicht verfügbar → in „Prüfung lokaler Quellen" begründen.
9. `scripts/scorecard.py` erkennt diese Struktur und bewertet 0–100 (Bestanden ab 70).
