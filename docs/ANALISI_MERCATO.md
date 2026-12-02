# IWS - Analisi di mercato e proposta smoke test (2 dicembre 2026)

Metodo: solo dati letti sulle fonti indicate (data di lettura 02/12/2026). Le righe "IPOTESI" sono proposte, non fatti. Le righe "DA VERIFICARE" non le ho controllate.

## 1. Contesto di mercato (fatti)

- Hetzner ha alzato i prezzi piu volte nel 2026: dal 1 aprile cloud +30/43% circa, dal 15 giugno nuovi ordini quasi raddoppiati in media. I piani Cost-Optimized (CX/CAX) risultavano "non disponibili" all'ordine il 20/10/2026. Fonti: https://www.tomshardware.com/tech-industry/hetzner-to-raise-prices-by-up-to-37-percent-from-april-1 , https://www.bitdoze.com/hetzner-cloud-cost-optimized-plans/ , https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/
- OVHcloud ha previsto rincari del 5-10% tra aprile e settembre 2026 (stessa fonte Tom's Hardware).
- Causa citata: costi di RAM e SSD. Quindi il prezzo del solo "server" non e un vantaggio difendibile per un rivenditore piccolo.
- Server in Italia dichiarati: Aruba Cloud, Seeweb, Serverplan (per loro dichiarazione), OVHcloud (Milano). Register.it vende in italiano ma, secondo la guida SSD Nodes di ottobre 2026, ospita i VPS nei Paesi Bassi. Fonte: https://www.ssdnodes.com/learn/lang/it/vps-providers-in-italy-compared (sito di un concorrente: confrontare con i listini ufficiali).
- Aruba dice che il cliente configura e gestisce i propri backup e che non fa copie aggiuntive. Fonte: https://www.positioniseverything.net/tools/aruba-cloud/ (riassume le pagine Aruba del 9/10/2026).
- Seeweb: backup giornaliero solo nei piani cloud hosting. Fonte: https://www.punto-informatico.it/hosting-seeweb/
- Un VPS non gestito costa circa 10-20 $/mese, un gestito 40-120 $/mese. Fonte: https://www.techradar.com/pro/the-pros-and-cons-of-managed-vps-hosting

## 2. Concorrenti e prezzi (IVA esclusa, da ricontrollare nel carrello)

| Provider | Piano | Prezzo/mese | Fonte |
|---|---|---|---|
| Aruba Cloud | VPS H.2-4 / H.4-8 / H.8-16 / H.16-32 (prezzi scontati) | 11,49 / 22,49 / 44,49 / 88,49 EUR | https://www.arubacloud.com/baremetal-vps/vps-server-virtuali-privati/vps-card |
| Aruba | Cloud VPS OpenStack Starter / OpenStack | da 1,99 / da 6,29 EUR | https://www.aruba.it/en/cloud-price-list.aspx |
| Serverplan | VPS 1 (1 vCPU, 1 GB) / VPS 3 (4 vCPU, 8 GB) / Starter | 5 / 15 / 43 EUR | guida SSD Nodes (sopra) |
| Register.it | VPS X8 (6 vCPU, 8 GB, 300 GB) | 41,30 EUR | guida SSD Nodes (sopra) |
| Hetzner | CAX11 dopo giugno 2026 | 5,99 EUR (disponibilita limitata) | https://www.bitdoze.com/hetzner-cloud-cost-optimized-plans/ |
| OVHcloud | VPS-1 (2 vCore, 4 GB) | 3,81 EUR | guida SSD Nodes (sopra) |
| Seeweb / Serverplan | cloud hosting 8 GB: 123,22 / 139,60 EUR (periodo da verificare) | vedi fonte | https://supporthost.com/?p=20592 |

Elenco listini ufficiali da usare per ricontrollare: https://www.arubacloud.com/pricing , https://www.seeweb.it , https://www.serverplan.com , https://www.register.it , https://www.netsons.com , https://www.ovhcloud.com/it/ , https://www.hetzner.com/cloud

## 3. Banche dati da servire (URL)

Verificate (licenza letta):
- IPA, Indice dei domicili digitali della PA (AgID): dati CC BY 4.0, include PEC, codice fiscale, codici ISTAT. https://indicepa.gov.it/ipa-dati/
- ISTAT open data: CC BY 4.0, riuso anche commerciale citando la fonte, download CSV/JSON/SDMX. https://www.istat.it/dati/open-data/
- Catalogo nazionale dati aperti (AgID): https://www.dati.gov.it (il CAD prevede riuso anche commerciale per i dati di tipo aperto).

DA VERIFICARE (URL e licenza non controllati):
- ANAC dati appalti: https://dati.anticorruzione.it
- Agenzia delle Entrate, quotazioni OMI: https://www.agenziaentrate.gov.it
- OpenStreetMap (licenza ODbL, obbligo di attribuzione): https://www.openstreetmap.org/copyright
- Eurostat: https://ec.europa.eu/eurostat

Nota: l'IPA e gia esportata da un servizio terzo su Apify (https://apify.com/nobler_zirconia/italy-pa-directory), quindi un semplice "elenco PEC enti" ha poca difesa. Il valore possibile sta in unione di piu fonti, aggiornamento e consegna via API.

## 4. Proposte da testare (IPOTESI)

Regola: nessun servizio reale prima del test. Una scheda prodotto digitale in `_negozio/` con prezzo in centesimi, pulsante preordine/lista d'attesa (il tracker ordini smoke test c'e gia), tempo di consegna "su richiesta".

| # | Offerta | Prezzo ipotesi | Server/DB necessari | Motivo |
|---|---|---|---|---|
| 1 | Backup esterno in Italia per VPS di altri (Aruba ecc.) | 9-19 EUR/mese | storage + script, nessun DB cliente | Aruba non fa copie oltre quelle del cliente |
| 2 | VPS gestito (patch, monitoraggio, backup) su infrastruttura italiana | 39-79 EUR/mese | VPS rivenduto + panello di controllo | il gestito sul mercato costa 40-120 $ |
| 3 | Migrazione da Hetzner/estero a server in Italia | 149-490 EUR una tantum | nessuno | rincari e piani non ordinabili |
| 4 | Sito statico gestito (Jekyll su Pages, dominio, form) dai tuoi template | 19-49 EUR/mese | nessuno, hai gia il template | riuso di mistraltemplate1 |
| 5 | Audit sicurezza/GDPR di un VPS (checklist + report) | 99-249 EUR una tantum | nessuno | backup e sicurezza a carico del cliente |
| 6 | API dati PA (IPA + ISTAT unite, aggiornate) | 15-49 EUR/mese | piccolo server + DB | difesa debole, vedi nota sopra |

Ordine consigliato per il primo giro di test: 1, 3, 5 (costo quasi zero per testare), poi 2 e 4. La 6 solo se vuoi lavorare sui dati.

## 5. Come misurare (soglie da decidere con te)

- 2-3 settimane per offerta, traffico da ricerca/annunci piccoli o contatti diretti.
- Segnale forte: clic su preordine/lista d'attesa e almeno qualche richiesta reale. I "mi piace" non contano.
- Registrare tutto in `registro.md` del progetto validazione-mercato (cartella Desktop\repository\validazione-mercato).
- Non scrivere prezzi o numeri sul sito che non siano verificati.

## 6. Limiti di questa analisi

- Dimensione del mercato italiano e domanda reale: NON misurate. Servono ricerche parole chiave e interviste.
- Alcuni prezzi vengono da guide di terzi; vanno confrontati con i listini ufficiali prima di pubblicarli.
- Licenze delle fonti "DA VERIFICARE" non controllate.
