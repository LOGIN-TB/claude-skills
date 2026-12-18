# LOGIN Claude Skills

Agent Skills zur freien Nutzung. Ein Skill ist eine Markdown-Datei mit Anweisungen, die Claude lädt, sobald sie zum jeweiligen Auftrag passt. Das Format folgt dem SKILL.md-Standard und funktioniert in Claude Code, in der Claude-App (claude.ai, Desktop, Cowork) und über die API.

## Enthaltene Skills

### vermenschlichen

Schreibregeln für natürliche, sachliche deutsche Texte: Artikel, E-Mails, Berichte und Social-Media-Posts. Direkt aufrufbar mit `/vermenschlichen`, um vorhandene Entwürfe zu überarbeiten. Fakten, Aussageabsicht und persönliche Stimme bleiben erhalten; Medium und Auftrag haben Vorrang vor pauschalen Stilregeln.

Er reduziert schematische Sprachmuster, wenn sie den Text verschlechtern: aufgeblähte Bedeutungszuschreibung, Werbesprache, vage Autoritäten („Studien zeigen"), gehäufte Gedankenstriche, mechanische Verbindungswörter, das Schema „nicht nur …, sondern auch", ausweichende Verben statt „ist/hat", erzwungene Synonym-Rotation, Fazit- und Herausforderungen-Bausteine, Inline-Header-Listen mit fetten Schlagwörtern, Chatbot-Zitierreste und Meta-Sätze über den eigenen Entwurf. Am Ende steht ein Selbstcheck, den Claude vor der Ausgabe durchgeht.

Dazu kommt, was oft übersehen wird: ein Abschnitt darüber, welche Merkmale gerade *kein* Hinweis auf KI sind (fehlerfreie Grammatik, förmlicher Ton, ein einzelnes Verbindungswort). Er verhindert, dass Texte beim Überarbeiten künstlich verschlechtert werden.

Grundlage sind die Sammlungen der Wikipedia-Communitys: [Anzeichen für KI-generierte Inhalte](https://de.wikipedia.org/wiki/Wikipedia:Anzeichen_f%C3%BCr_KI-generierte_Inhalte) (deutsch) und [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (englisch).

Neu in Version 1.3.0: Der Skill nimmt sich Beweis- und Behauptungsetiketten vor, die in Claude-Ausgaben oft vorkommen: „Das ist kein Beweis dafür, dass …“, „Das ist eine Behauptung, die noch nicht überprüft wurde“, „Der Beweis:“ oder Rubriken wie „Verifiziert:“ und „Nicht belegt:“. Statt den Beweiswert zu bewerten, sagt der Text, was man weiß, woher es stammt und was fehlt. Eine Tabelle zeigt Umformulierungen. Der Skill selbst ist von diesen Wendungen befreit, und die Beschreibung schließt jetzt auch deutsche Chat-Antworten ein.

Neu in Version 1.2.0: Der Skill folgt beim Überarbeiten einem festen Ablauf, der bei Relevanz, Dichte und Substanz beginnt und erst danach an Wortwahl und Artefakte geht. Neu aufgenommen sind die Muster, die die Wikipedia-Seiten seit Sommer 2026 beschreiben: vage Verknüpfungen („im Zusammenhang mit“), angekündigte Relevanz („Das ist wichtig, weil …“), Absicherungsformeln („ist als … zu verstehen, nicht als …“), KI-typische Änderungsnotizen und Ratschläge im Ergebnistext. Dazu kommen Erkenntnisse aus Studien von 2025 und 2026, etwa zu Nominalstil, englischer Satzlogik im KI-Deutsch und gleichförmigen Antworten. Die Gedankenstrich-Regel warnt jetzt auch vor der Überkorrektur zu reinen Punkt-und-Komma-Texten. Konkrete Wortlisten, Zitierartefakte je Anbieter und Platzhalter stehen mit Prüfdatum und Quellenverzeichnis in [`references/musterkatalog.md`](skills/vermenschlichen/references/musterkatalog.md). Der Abschnitt zu Herkunftskennzeichen ist auf dem Stand der Anthropic-Dokumentation vom November 2026, nennt die Grenzen von Detektoren und den Prüfpunkt aus Art. 50 EU AI Act. Unsichtbare Unicode-Zeichen werden nicht pauschal entfernt, weil C2PA-Nachweise in Texten darauf beruhen können.

Seit Version 1.1.0 unterscheidet der Skill sprachliche Auffälligkeiten, KI-Detektoren und technische Herkunftskennzeichen. Er erläutert die Grenzen von Claudes Textwasserzeichen und C2PA anhand der [Anthropic-Dokumentation](https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content). Natürlichere Sprache sagt nichts darüber, ob ein Mensch den Text geschrieben hat; Nichterkennbarkeit oder Wasserzeichenfreiheit werden nicht versprochen.

→ [`skills/vermenschlichen/SKILL.md`](skills/vermenschlichen/SKILL.md)

### zustellbarkeit

Prüft, warum eine E-Mail im Junk landet — und zwar an Aufbau und Inhalt, nicht an SPF,
DKIM und DMARC. Zwei Anwendungsfälle: einen eigenen Entwurf vor dem Versand durchsehen,
oder eine empfangene `.eml` auswerten und verstehen, wer sie einsortiert hat und woran.
Direkt aufrufbar mit `/zustellbarkeit`.

Der Skill bringt ein Prüfskript mit, das die mechanisch entscheidbaren Fälle deterministisch
findet: sichtbarer Linktext, der eine andere Domain nennt als das Linkziel; ein
`List-Unsubscribe-Post` ohne den zugehörigen `List-Unsubscribe`-Header, wie ihn RFC 8058
verlangt; `References`, das auf die eigene Message-ID zeigt; nachgebaute Zitatblöcke ohne
echten Vorgänger; sichtbare Seriendruckreste im Betreff; versteckte Zählpixel; auseinander
fallende Absender-, Link- und Bilddomains. Dazu inhaltliche Auslöser wie unbelegte Zahlen,
Superlative ohne Beleg und Angstrahmen als Einstieg. Bei empfangenen Nachrichten liest es
zusätzlich das Urteil der Gegenseite aus den Kopfzeilen.

Zwei Grenzen sind fest eingebaut. Der Skill sagt keine Zustellung voraus — Domainalter,
Versandhistorie und Beschwerdequote stehen nicht im Text, deshalb gibt es auch keine
Gesamtnote. Und er tarnt nichts: Ein Auslöser wird beseitigt, indem der Mangel beseitigt
wird. Ist eine Nachricht nur deshalb Spam, weil sie unerwünschte Werbung ist, verweist er
auf `cold-email` statt am Text zu drehen. Das Skript läuft rein lokal und ruft keine Links
oder Bilder der geprüften Nachricht ab.

→ [`skills/zustellbarkeit/SKILL.md`](skills/zustellbarkeit/SKILL.md) · [Anleitung](docs/zustellbarkeit-anleitung.md)

### Apple HIG (`apple-hig`)

Entwickelt und prüft Anwendungen nach Apples **Human Interface Guidelines**: plattformgerechte Navigation, Komponenten, adaptive Layouts, Typografie, Farben, Materialien/Liquid Glass, Accessibility und Eingaben. Für neue native Apple-Apps, UI-Redesigns, UX-Audits und ausdrücklich HIG-inspirierte Web/PWA-Oberflächen.

Der Skill übersetzt Empfehlungen in konkrete Implementierungs- und Abnahmekriterien. Er verlangt funktionierende Hauptabläufe, relevante Lade-/Leer-/Fehlerzustände und reale Prüfbelege statt bloßer „Apple-Optik“. Ein reiner Auditauftrag bleibt lesend. Apple-Empfehlungen, eigene Engineering-Ableitungen und Produktentscheidungen sind getrennt; spezielle Technologien werden nur bei tatsächlichem Bedarf eingebaut.

Grundlage ist eine Auswertung von **173 navigationsverlinkten HIG-Seiten** (Stand 29. Oktober 2026), darunter 64 Komponenten. Mitgeliefert werden Fachreferenzen, ein Quelleninventar, Agentenauftrag, Plan-/Auditvorlagen und ein lokal ausführbarer Python-Validator. Dieser prüft ausschließlich Auditstruktur und Status, nicht die tatsächliche Anwendung. Keine Apple-Zertifizierung oder App-Store-Freigabezusage; visuelle Medien und externe API-Dokumentationen wurden nicht vollständig untersucht.

```text
/plugin install apple-hig@login-skills
/apple-hig:apple-hig Prüfe unsere Anwendung anhand der Apple HIG und dokumentiere Befunde mit Quellen und Prüfbelegen.
```

Bei manueller Installation lautet der Aufruf `/apple-hig`. Bestehenden Marketplace bei Bedarf zuerst mit `/plugin marketplace update login-skills` aktualisieren.

→ [Skill](skills/apple-hig/SKILL.md) · [Überblick](skills/apple-hig/README.md) · [Installation, Beispiele und Audit-Anleitung](docs/apple-hig-anleitung.md) · [Prüfbericht](docs/apple-hig-pruefbericht.md)

### Gegenprobe für Claude Code (`gegenprobe`)

Vier Skills, mit denen Claude Code die eigene Arbeit prüft, statt nur „fertig“ zu melden. Angeregt durch Addy Osmanis Beitrag [How I use Claude Code to build apps](https://x.com/addyosmani/status/2132737146096353512) und auf deutsche Projekte übertragen.

| Befehl | Wann | Was passiert |
|---|---|---|
| `/gegenprobe:zielklar` | vor der Umsetzung | Auftrag mit Ziel aus Anwendersicht, Grenzen, Rückfragepunkten und Akzeptanztests. Ändert nichts. |
| `/gegenprobe:pruefstand` | einmal je Projekt | prüft, ob Claude das Projekt starten, zurücksetzen und bedienen kann, und entwirft einen projekteigenen `verify`-Skill. Schreibt erst nach Freigabe. |
| `/gegenprobe:pruefen` | nach „fertig“ | unabhängige Gegenprobe in einem Subagenten ohne Chatverlauf, Soll und Ist je Fall, nur wiederholbare Abweichungen. Ändert nichts. |
| `/gegenprobe:nachlese` | am Ende der Sitzung | sammelt, wo der Mensch eingreifen musste, und schlägt CLAUDE.md-Zeilen, Tests oder Skills vor. Schreibt erst nach Freigabe. |

Alle vier laufen nur auf ausdrücklichen Aufruf. Dazu gehört eine Übung zum Durchklicken im Browser, ein Angebotsrechner mit eingebautem Fehler und eine zweite Version mit verstecktem Fehler, sowie ein achtseitiges Praxisheft.

```text
/plugin install gegenprobe --marketplace LOGIN-TB/claude-skills
```

→ [Übung und Anleitung](uebungen/gegenprobe/README.md) · [Praxisheft (PDF)](uebungen/gegenprobe/claude-code-gegenprobe.pdf) · [Download-Paket (ZIP)](https://github.com/LOGIN-TB/claude-skills/releases/download/gegenprobe-v1.0.0/gegenprobe-uebung.zip)

### DACH-Marketing-Suite

Dreizehn deutschsprachige Skills für Marketing, Recherche und Redaktion, zugeschnitten auf Deutschland, Österreich und die Schweiz. Was sie von generischen Marketing-Skills unterscheidet, ist die Arbeitshaltung: Aussagen brauchen Belege mit Quelle und Datum, Schätzungen bleiben als Schätzungen kenntlich, personenbezogene Daten werden minimiert, Deutschland gilt bei deutschem Auftrag als sichtbar gekennzeichnete Annahme (Österreich und Schweiz separat), und externe Aktionen wie Versand, Veröffentlichung, Tracking oder Käufe brauchen eine gesonderte Freigabe. Rechtsverweise sind Prüfpunkte, keine Rechtsberatung.

Jeder Skill lässt sich mit seinem Namen direkt aufrufen, etwa `/seo-audit`.

| Skill | Aufgabe |
|---|---|
| [`ai-seo`](skills/ai-seo/SKILL.md) | Sichtbarkeit, Zitierung und Empfehlung in KI-Antwortsystemen prüfen und verbessern. Trennt Abruf, Zitierung, Erwähnung und Empfehlung und weist unbelegte KI-Rankingfaktoren zurück. |
| [`seo-audit`](skills/seo-audit/SKILL.md) | Crawling, Indexierung, Rendering, Leistung, Onpage, hreflang und Migrationen mit reproduzierbarer Evidenz prüfen und priorisieren. Bleibt lesend. |
| [`product-marketing`](skills/product-marketing/SKILL.md) | Produktmarketing-Kontext als `.agents/product-marketing.md` pflegen: ICP, Jobs-to-be-Done, Nutzenversprechen, Einwände, Belegklassen. Grundlage für die übrigen Skills. |
| [`social`](skills/social/SKILL.md) | Organische Social-Media-Inhalte planen, verfassen und wiederverwenden, mit Werbekennzeichnung, Rechteprüfung, Alt-Texten und aktuellen Plattformregeln. |
| [`cold-email`](skills/cold-email/SKILL.md) | B2B-Outreach entwerfen und prüfen: § 7 UWG, die kumulative Bestandskundenausnahme, Datenherkunft, Sperrlisten. Liefert nur Entwürfe mit sichtbarem Versandblocker. |
| [`competitors`](skills/competitors/SKILL.md) | Vergleichs- und Alternativseiten mit Aussagenverzeichnis, Preisstichtag und symmetrischer Bewertung. Prüft § 6 UWG und Markenrecht konservativ. |
| [`competitor-profiling`](skills/competitor-profiling/SKILL.md) | Profile einzelner Anbieter aus öffentlichen Quellen, mit Claim-Ledger, der Tatsache, Anbieterangabe, Schätzung und Hypothese auseinanderhält. |
| [`content-strategy`](skills/content-strategy/SKILL.md) | Themenfelder, Redaktionsplan und Backlog aus Nachfrage, Evidenz und tatsächlicher Produktionskapazität. Schützt vor dünnen Massenseiten. |
| [`copywriting`](skills/copywriting/SKILL.md) | Website-Texte, die Fähigkeit, Wirkung und Beleg verbinden. Erhält Einschränkungen statt sie zu glätten und verzichtet auf manipulative Muster. |
| [`customer-research`](skills/customer-research/SKILL.md) | Interviews, Umfragen und Auswertungen mit Zweckbindung, Einwilligung, Pseudonymisierung und Auswertung im Stichprobenrahmen. Trennt Befund von Entscheidung. |
| [`image`](skills/image/SKILL.md) | Bildbriefings, Screenshots, generative Bilder, Stockrouten, Optimierung und deutsche Alt-Texte. Klärt Herkunft und Rechte vor der Produktion. |
| [`lead-magnets`](skills/lead-magnets/SKILL.md) | Gated Content mit minimalen Formularen, von der Auslieferung getrennter Marketingeinwilligung und Einordnung von Double-Opt-in und TDDDG. |
| [`marketing-ideas`](skills/marketing-ideas/SKILL.md) | Hypothesen zu Experimentsteckbriefen mit Metrik, Laufzeit, Budget und Stopkriterium. Sortiert Untragbares vor der Bewertung aus. |

Die dreizehn Skills sind kuratierte Bearbeitungen der MIT-lizenzierten [`coreyhaines31/marketingskills`](https://github.com/coreyhaines31/marketingskills). Herkunft, geprüfter Upstream-Commit und die konkreten Abweichungen stehen in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) und [docs/UPSTREAM-AENDERUNGEN.md](docs/UPSTREAM-AENDERUNGEN.md).

## Installation

### Claude Code

Das Repo einmalig als Plugin-Marketplace registrieren:

```
/plugin marketplace add LOGIN-TB/claude-skills
```

Danach einzelne Skills installieren:

```
/plugin install vermenschlichen@login-skills
/plugin install seo-audit@login-skills
/plugin install gegenprobe@login-skills
```

Ab Claude Code 2.1.275 geht beides in einem Schritt, zum Beispiel `/plugin install gegenprobe --marketplace LOGIN-TB/claude-skills`.

Oder die komplette Marketing-Suite als Bündel:

```
/plugin install marketing-dach@login-skills
```

**Entweder das Bündel oder einzelne Marketing-Skills, nicht beides.** Das Bündel enthält alle dreizehn Skills; wer zusätzlich einen davon einzeln installiert, lädt ihn doppelt.

Updates holst du dir mit `/plugin marketplace update login-skills`.

### Claude Code, manuell

Skill-Ordner direkt kopieren, wahlweise persönlich oder pro Projekt:

```bash
git clone https://github.com/LOGIN-TB/claude-skills.git
cp -r claude-skills/skills/vermenschlichen ~/.claude/skills/
cp -r claude-skills/skills/zustellbarkeit ~/.claude/skills/
```

Alle dreizehn Marketing-Skills auf einmal, ohne `catalog.json` und `curation.json`:

```bash
for s in ai-seo seo-audit product-marketing social cold-email competitors \
         competitor-profiling content-strategy copywriting customer-research \
         image lead-magnets marketing-ideas; do
  cp -r "claude-skills/skills/$s" ~/.claude/skills/
done
```

`~/.claude/skills/` gilt für alle Projekte, `.claude/skills/` im Projektordner nur dort und lässt sich mit dem Team versionieren. Neu kopierte Skills erscheinen erst in einer neuen Sitzung.

### Claude-App (claude.ai, Desktop, Cowork)

Custom Skills werden als ZIP hochgeladen. Der Ordnername im Archiv muss dem Skill-Namen entsprechen, sonst schlägt der Upload fehl.

```bash
cd skills
zip -r vermenschlichen.zip vermenschlichen
zip -r seo-audit.zip seo-audit
```

Jeder Skill braucht ein eigenes Archiv; ein Sammelarchiv über mehrere Ordner nimmt die App nicht an.

Danach unter [claude.ai/customize/skills](https://claude.ai/customize/skills) auf „+" → „Create skill" → „Upload a skill" und die ZIP-Datei auswählen. Hochgeladene Skills sind privat für den eigenen Account. Team- und Enterprise-Organisationen verteilen sie über die Organisationseinstellungen.

### API

Über die [Skills API](https://docs.claude.com/en/api/skills-guide) lässt sich der Skill als Ressource anlegen und an Anfragen hängen.

### Andere Agenten

SKILL.md ist ein offenes Format aus Markdown mit YAML-Frontmatter. Agenten ohne eigene Skill-Unterstützung nehmen den Text unterhalb des Frontmatters als System-Prompt oder Custom Instruction.

## Aufbau des Repos

```
.claude-plugin/marketplace.json   Marketplace-Definition für Claude Code
skills/<skill-name>/SKILL.md      ein Ordner je Skill, Ordnername = Feld "name"
uebungen/                         Übungen zum Ausprobieren, zum Beispiel uebungen/gegenprobe
skills/catalog.json               Herkunft und Art jedes kuratierten Skills
skills/curation.json              Version, Änderungskategorien und Prüffelder je Skill
docs/                             Kuratierungsrichtlinie, Terminologie, Quellenregister,
                                  Abweichungen gegenüber Upstream, Anleitungen
tests/                            Testfälle für mitgelieferte Skripte
licenses/                         geprüfte Lizenztexte der Ausgangsprojekte
THIRD_PARTY_NOTICES.md            Herkunft und Lizenzen abgeleiteter Skills
```

Jede SKILL.md beginnt mit einem Frontmatter-Block aus `name` und `description`. Der Name ist zugleich der Slash-Befehl, unter dem sich der Skill direkt aufrufen lässt. Die Beschreibung entscheidet darüber, ob Claude den Skill von sich aus im richtigen Moment lädt, und sollte deshalb benennen, was der Skill tut und wann er greifen soll.

```yaml
---
name: skill-name
description: Was der Skill tut und wann er verwendet werden soll.
---
```

## Herkunft und Kuratierung

`vermenschlichen`, `zustellbarkeit`, `apple-hig` und die vier Skills des Plugins `gegenprobe` sind Eigenentwicklungen. `gegenprobe` überträgt Ideen aus einem Beitrag von Addy Osmani in eigene deutsche Anleitungen; es enthält keine übernommenen Texte und ist keine Veröffentlichung von Anthropic oder Addy Osmani. Apple HIG nutzt Apples Dokumentation als fachliche Quelle; die Apple-Originalmaterialien sind nicht MIT-lizenziert durch dieses Repository. Die dreizehn Marketing-Skills sind kuratierte deutsche Fassungen eines MIT-lizenzierten Ausgangsprojekts; sie sind weder wörtliche Übersetzungen noch offizielle Ausgaben davon.

- [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) — Herkunft, geprüfter Commit, Lizenztexte
- [docs/KURATIERUNGSRICHTLINIE.md](docs/KURATIERUNGSRICHTLINIE.md) — Maßstab für die Bearbeitungen
- [docs/UPSTREAM-AENDERUNGEN.md](docs/UPSTREAM-AENDERUNGEN.md) — Abweichungen je Skill
- [docs/TERMINOLOGIE.md](docs/TERMINOLOGIE.md) — Schreibstandard und Begriffe
- [docs/QUELLENREGISTER.md](docs/QUELLENREGISTER.md) — autoritative Quellen und Prüfeinstiege

Die Installation eines Skills autorisiert keine darin beschriebene externe Aktion. Vor Versand, Veröffentlichung, Tracking, Käufen oder Kontoänderungen bleibt eine konkrete Freigabe erforderlich. Rechtsverweise in den Skills sind Prüfpunkte, keine Rechtsberatung.

## Beiträge

Fehler, Ergänzungen und neue Skills gern als Issue oder Pull Request. Details in [CONTRIBUTING.md](CONTRIBUTING.md).

## Lizenz

[MIT](LICENSE)
