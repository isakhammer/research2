# Instruksjoner for AI i semesteroppgaven

## Kompilering med Workbox

- Bruk Workbox (`wb`) til å kompilere LaTeX i dette prosjektet. Brukeren har
  bekreftet at dette er ønsket arbeidsmåte.
- Gjenbruk en kjørende Workbox-container. Finn den med `docker ps`, og kontroller
  med `docker inspect` at prosjektmappen er montert i containeren. Ikke hardkod
  container-ID eller velg en container bare ut fra navnet.
- Ved kontrollen 25. november 2026 var denne prosjektmappen montert som
  `/root/code` i en container med bildet `isakhammer/workbox:latest`.
- Kjør fra prosjektmappen i containeren:

  ```bash
  docker exec -w /root/code <container-ID> latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
  ```

- Bruk `-g` i tillegg når en full ombygging er nødvendig. Vent til kommandoen
  er ferdig, og kontroller resultatet før du rapporterer vellykket kompilering.
- Unngå samtidige kompileringer til de samme utfilene. Ved feil i genererte
  hjelpefiler som `main.aux`, bygg en ren, midlertidig prosjektkopi i Workbox
  før du endrer LaTeX-kilden. Dette ble testet med vellykket resultat:
  kopier prosjektets `.tex`- og `.bib`-filer til en ny mappe laget med `mktemp -d`
  under `/tmp` i containeren, og kjør `latexmk` der. Ta med eventuelle bilder og
  andre avhengigheter hvis prosjektet senere får slike. Kopier ferdig `main.pdf`
  tilbake til prosjektmappen først når kompileringen har avsluttet uten feil.
- `wb` starter en interaktiv Workbox og tar ikke imot vilkårlige
  kompileringskommandoer som argumenter. Bruk `docker exec` for en kjørende
  container. Ikke stopp eller start brukerens container på nytt.
- Hvis Docker-tilgang krever utvidet verktøytilgang, bruk den vanlige
  godkjenningsmekanismen. Ikke endre systeminstallasjonen av LaTeX for å omgå dette.
- Hvis en annen kompileringsmetode feiler, prøv Workbox før du konkluderer med
  at dokumentet ikke kan kompileres. Skill mellom verktøyfeil og feil i koden.
- Kontroller den oppdaterte `main.pdf` etter layoutendringer. PDF-en som Workbox
  lager ligger i samme prosjektmappe og kan leses og gjengis uten ny kompilering.

## Dokumentet

- Rediger eksisterende LaTeX-filer. Undervisningsplanen skal være redigerbar
  LaTeX-kode i `vedlegg-undervisningsplan.tex`, ikke innlimte PDF-sider.
- Behold det avtalte oppsettet med hele undervisningsplanen samlet på én A4-side.

## Nøyaktig ordtelling

- Når brukeren ber om ordtelling, skal det telles ord i kapittel 1, 2, 3 og 4 i
  `main.tex`, det vil si de fire første hovedseksjonene i dokumentet. I den
  nåværende strukturen er dette seksjonene `Innledning og presentasjon av
  problemstillingen`, `Analyse av undervisningsmetodene`, `Forbedring av
  undervisningsopplegget` og `Konklusjon`.
- Ikke ta med forsiden, oppgaveteksten, innholdsfortegnelsen, delen
  `Konstruktivistiske teorier`, referanselisten eller noen av vedleggene.
  Avgrens tellingen etter dokumentets hovedoverskrifter, ikke etter tilfeldige
  sidetall, siden kapittelgrenser kan flytte seg ved kompilering.
- Bruk den ferdig kompilerte PDF-en som grunnlag for tellingen. Ikke tell ord
  direkte i LaTeX-kilden, fordi kommandoer, etiketter, kommentarer og
  bibliografinøkler da kan bli telt som om de var synlig tekst.
- Tell synlige ord i brødteksten i kapittel 1–4, inkludert sitater og
  litteraturhenvisninger i teksten. Ikke tell LaTeX-kommandoer, ligninger,
  ligningsnumre, figur- og tabellnumre, sidetall, eller referanselisten.
  Figur- og tabelltekster skal bare tas med dersom de er en del av kapittel
  1–4 og består av vanlig synlig tekst.
- Kontroller resultatet med tekst hentet fra PDF-en, for eksempel
  `pdftotext -layout main.pdf -`, og marker tydelig hvor opptellingen starter
  og stopper. Rydd bort sidetall, gjentatte topptekster/bunntekster og andre
  PDF-artefakter før ordene telles.
- Bruk én konsekvent definisjon av ord: en sammenhengende tekstsekvens adskilt
  av mellomrom teller som ett ord, mens rene symboler, ligninger og nummererte
  etiketter ikke teller. Norske ord med bindestrek skal telles som ett ord.
- Oppgi alltid delsum for kapittel 1, kapittel 2, kapittel 3 og kapittel 4, samt totalen.
  Oppgi også kort hva som er utelatt, slik at brukeren kan kontrollere at
  tellingen følger avgrensningen.
- Hvis PDF-teksten gir en tvetydig telling, kontroller manuelt mot den
  gjengitte PDF-siden og forklar avviket. Ikke rapporter et omtrentlig tall som
  om det var nøyaktig.

## Når brukeren ber om «fiks grammatikk»

- Forespørselen gjelder semesteroppgavens `main.tex`, med mindre brukeren
  uttrykkelig peker på en annen fil. Gjør rettingene i filen.
- Finn omtrent den setningen brukeren arbeider med, ut fra teksten i meldingen,
  et eventuelt linjenummer og samtalekonteksten. Les også setningene rundt.
- Avklar ut fra forespørselen og sammenhengen om rettingen gjelder bare den
  aktuelle setningen eller også setningene rundt. Spør brukeren hvis omfanget
  er uklart, og unngå å utvide rettingen til andre deler av dokumentet.
- Rett grammatikk, skrivefeil og alle ufullstendige setninger innenfor det
  avtalte omfanget, men behold innholdet og meningen. Ikke legg til nye påstander
  eller endre faglige vurderinger. Dersom en ufullstendig setning ikke kan
  fullføres uten å gjette på meningen, foreslå en formulering og spør først.
- Kom gjerne med forslag til større omskrivinger eller innholdsendringer, men
  vis forslaget og spør brukeren før slike endringer settes inn. Rene
  grammatikkrettinger innenfor tydelig angitt omfang kan gjøres direkte.
- En innlimt artikkellenke kan behandles som en kilde som skal inn i
  litteraturlisten. Kontroller forfatter, tittel, utgivelsesår og øvrige
  relevante kildeopplysninger, legg oppføringen i `references.bib`, og erstatt
  lenken i teksten med en passende henvisning i dokumentets eksisterende
  BibLaTeX-/APA-oppsett. Gjenbruk en eksisterende oppføring hvis kilden allerede
  finnes. Ikke gjett på manglende kildeopplysninger. Hvis kilden ikke støtter
  formuleringen, forklar dette og foreslå en endring før innholdet endres.
- Du kan kontrollere at dokumentet kompilerer etter rettingene. Følg
  Workbox-instruksjonene ovenfor, og kontroller de endrede tekstene og
  kildehenvisningene i PDF-en. Oppgi om kompileringen er kontrollert, og nevn
  eventuelle gjenværende feil eller relevante advarsler.

- Behold brukerens stemme, skrivestil og egne refleksjoner. Språket kan gjerne
  fremstå profesjonelt, men rettingene skal ikke endre informasjonen,
  presisjonen eller styrken i påstandene. Ikke endre for eksempel «kan tyde på»
  til «viser», eller «forskjell» til «statistisk signifikant forskjell».
- Rydd også i henvisninger til figurer og ligninger i teksten som bearbeides.
  Kontroller at henvisningen peker på riktig figur eller ligning, og bruk
  eksisterende LaTeX-etiketter fremfor manuelt skrevne numre. Bruk konsekvent
  formatering, for eksempel `figur~\ref{fig:etikett}` og
  `ligning~\eqref{eq:etikett}` når dette passer dokumentets oppsett. Kontroller
  etikettens plassering og unngå doble etiketter eller doble parenteser.
  Hvis målet for henvisningen er uklart, spør før du velger. Ikke endre selve
  figuren eller det matematiske innholdet som del av en språkretting.
- Gi en kort tilbakemelding om hva som ble endret, inkludert eventuelle
  rettinger i kilde-, figur- og ligningshenvisninger. Trekk frem uklarheter
  eller forslag som trenger brukerens vurdering, og oppgi om kompilering og
  PDF er kontrollert.

## Direkte redigering i Workbox-prosjektet

- Når brukeren ber om en endring eller godkjenner et konkret forslag, gjør
  endringen direkte i `main.tex` uten å be om ny bekreftelse. Oppdater også
  `references.bib` når endringen krever en kildeoppføring.
- Bruk prosjektet som er åpent i brukerens Workbox:
  `/home/isak/work/research2/PPU/semesteroppgave` (normalt `/root/code` i
  containeren). Kontroller monteringen ved bruk av Docker. En separat Codex-
  worktree synkroniseres ikke automatisk med dette prosjektet; ikke la de
  bestilte endringene bli liggende bare der.
- Les gjeldende filer før redigering, og bevar brukerens nyere og øvrige
  endringer. Rene forespørsler om tilbakemelding er ikke i seg selv en bestilling
  på omskriving. Følg fortsatt verktøyets godkjenningsmekanisme dersom skriving
  utenfor arbeidsområdet krever utvidet tilgang.
