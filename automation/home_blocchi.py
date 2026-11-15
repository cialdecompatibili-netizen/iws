# -*- coding: utf-8 -*-
# Home IWS (IT + EN) generata da questa tabella. Rilancio sicuro: python automation/home_blocchi.py
# PROGETTO PILOTA TEORICO: niente prezzi, regioni o garanzie reali. Ogni servizio e' "in progettazione".
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# (categoria it, categoria en, nome it, nome en, descrizione it, descrizione en)
S = [
 ("Compute","Compute","IWS Server","IWS Server","Server virtuali da avviare, fermare e ridimensionare a richiesta.","Virtual servers you start, stop and resize on demand."),
 ("Compute","Compute","IWS Funzioni","IWS Functions","Esegui codice a eventi, senza gestire un server.","Run code on events without managing a server."),
 ("Storage","Storage","IWS Storage","IWS Storage","Spazio a oggetti per file, immagini e backup, con accesso via API.","Object storage for files, images and backups, accessible via API."),
 ("Storage","Storage","IWS Backup","IWS Backup","Copie automatiche dei tuoi siti e dei tuoi dati, con ripristino.","Automatic copies of your sites and data, with restore."),
 ("Database","Databases","IWS Database","IWS Database","Database gestiti: crei, colleghi, esegui backup.","Managed databases: create, connect, back up."),
 ("Rete","Networking","IWS DNS","IWS DNS","Domini e record DNS gestiti da un unico pannello.","Domains and DNS records managed from one panel."),
 ("Rete","Networking","IWS CDN","IWS CDN","Contenuti serviti piu' vicino a chi li visita.","Content served closer to your visitors."),
 ("Sicurezza","Security","IWS Accessi","IWS Access","Utenti, ruoli e chiavi API con permessi minimi.","Users, roles and API keys with least privilege."),
 ("Gestione","Management","IWS Monitor","IWS Monitor","Stato dei servizi, log e avvisi in un solo posto.","Service status, logs and alerts in one place."),
 ("Applicazioni","Applications","IWS Email","IWS Email","Invio e ricezione di email per le tue applicazioni.","Sending and receiving email for your applications."),
]
T = {
 "it": dict(
  eb="Progetto pilota", h1="Il cloud di Ipermark. <em>Server, storage e database a consumo.</em>",
  lead="IWS e' l'idea di un piccolo cloud in stile Amazon Web Services, pensato per i siti e le applicazioni Ipermark. Oggi e' un progetto pilota: questa pagina racconta come sara'.",
  b1="Richiedi accesso anticipato", b2="Esplora i servizi",
  cyc=[("Console web","Un pannello per vedere e gestire tutto"),("API e CLI","Ogni azione disponibile anche da codice"),("A consumo","Paghi solo cio' che usi (modello da definire)"),("Per i siti Ipermark","Pensato per CartaCMS, Jekyll e PrestaShop")],
  se="Servizi", sh="Cosa ci sara' in IWS", sl="Le categorie ricalcano quelle dei grandi cloud. Tutti i servizi sono in progettazione.", st="In progettazione",
  pe="Perche' IWS", ph="Perche' un cloud tutto nostro",
  pl=[("Semplice","Meno opzioni, piu' chiarezza: solo cio' che serve davvero a un sito."),("A consumo","Risorse accese quando servono, spente quando no."),("API prima di tutto","Ogni funzione e' un'API: la console e' solo uno dei modi di usarla."),("Vicino ai progetti Ipermark","Integrato con gli strumenti che gia' usiamo.")],
  ie="Infrastruttura", ih="Parte piccola, cresce per gradi", il="Il modello teorico e' quello dei cloud pubblici: regioni, zone e servizi indipendenti. Si parte da una sola regione.",
  il2=[("Regione","Un'area con i suoi server (si parte da una)."),("Zona","Un gruppo isolato di server dentro la regione."),("Servizio","Ogni servizio e' separato e si usa da solo.")],
  me="Come funzionera'", mh="Dalla registrazione al primo server",
  ml=[("Crei l'account","Accesso con utenti e ruoli."),("Scegli un servizio","Per esempio un server o uno spazio di storage."),("Lo configuri","Da console o da API."),("Lo controlli","Stato, log e costi sotto controllo.")],
  ke="Contatti", kh="Vuoi seguire il progetto?", kl="Scrivici: ti avvisiamo quando c'e' qualcosa da provare.", kb="Scrivici"),
 "en": dict(
  eb="Pilot project", h1="The Ipermark cloud. <em>Servers, storage and databases on demand.</em>",
  lead="IWS is the idea of a small cloud in the style of Amazon Web Services, built for Ipermark sites and applications. Today it is a pilot project: this page describes how it will work.",
  b1="Request early access", b2="Explore services",
  cyc=[("Web console","One panel to see and manage everything"),("API and CLI","Every action also available from code"),("Pay as you go","Pay only for what you use (model to be defined)"),("For Ipermark sites","Built for CartaCMS, Jekyll and PrestaShop")],
  se="Services", sh="What IWS will offer", sl="Categories follow those of the large public clouds. Every service is in design.", st="In design",
  pe="Why IWS", ph="Why a cloud of our own",
  pl=[("Simple","Fewer options, more clarity: only what a website really needs."),("Pay as you go","Resources on when needed, off when not."),("API first","Every feature is an API: the console is just one way to use it."),("Close to Ipermark projects","Integrated with the tools we already use.")],
  ie="Infrastructure", ih="Start small, grow step by step", il="The theoretical model is that of public clouds: regions, zones and independent services. We start with a single region.",
  il2=[("Region","An area with its own servers (we start with one)."),("Zone","An isolated group of servers inside the region."),("Service","Each service is separate and used on its own.")],
  me="How it will work", mh="From sign-up to your first server",
  ml=[("Create an account","Access with users and roles."),("Pick a service","For example a server or a storage space."),("Configure it","From the console or the API."),("Keep control","Status, logs and costs in view.")],
  ke="Contact", kh="Want to follow the project?", kl="Write to us: we will let you know when there is something to try.", kb="Contact us"),
}
def build(l):
    t = T[l]; i = 0 if l == "it" else 1
    cyc = "".join('<div><b>%s</b><span>%s</span></div>' % c for c in t["cyc"])
    hero = '<div class="gc"><section class="ent-hero"><div class="gc-wrap gc-hero-in"><div><p class="gc-eyebrow">%s</p><h1 class="gc-h1">%s</h1><p class="gc-lead">%s</p><div class="gc-act"><a class="gc-btn gc-btn-a" href="__BASEURL__/contatti/">%s</a><a class="gc-btn gc-btn-o" href="#servizi">%s</a></div></div><div class="ent-cycle">%s</div></div></section></div>' % (t["eb"], t["h1"], t["lead"], t["b1"], t["b2"], cyc)
    cards = "".join('<div class="gc-pl ent-pl"><span class="n">%s</span><b>%s</b><p>%s</p><p>%s</p></div>' % (s[i], s[2+i], s[4+i], t["st"]) for s in S)
    serv = '<div class="gc"><section class="gc-sec gc-soft" id="servizi"><div class="gc-wrap"><p class="gc-eyebrow">%s</p><h2 class="gc-h2">%s</h2><p class="gc-lead">%s</p><div class="gc-plat ent-4">%s</div></div></section></div>' % (t["se"], t["sh"], t["sl"], cards)
    pl = "".join('<div class="gc-pl ent-pl"><b>%s</b><p>%s</p></div>' % p for p in t["pl"])
    perche = '<div class="gc"><section class="gc-sec" id="perche"><div class="gc-wrap"><p class="gc-eyebrow">%s</p><h2 class="gc-h2">%s</h2><div class="gc-plat ent-4">%s</div></div></section></div>' % (t["pe"], t["ph"], pl)
    il = "".join('<div class="gc-pl"><span class="n">%02d</span><b>%s</b><p>%s</p></div>' % (n+1, a, b) for n, (a, b) in enumerate(t["il2"]))
    infra = '<div class="gc"><section class="gc-sec gc-soft" id="infrastruttura"><div class="gc-wrap"><p class="gc-eyebrow">%s</p><h2 class="gc-h2">%s</h2><p class="gc-lead">%s</p><div class="gc-plat ent-4">%s</div></div></section></div>' % (t["ie"], t["ih"], t["il"], il)
    ml = "".join('<div class="gc-pl"><span class="n">%02d</span><b>%s</b><p>%s</p></div>' % (n+1, a, b) for n, (a, b) in enumerate(t["ml"]))
    metodo = '<div class="gc"><section class="gc-sec" id="metodo"><div class="gc-wrap"><p class="gc-eyebrow">%s</p><h2 class="gc-h2">%s</h2><div class="gc-plat ent-4">%s</div></div></section></div>' % (t["me"], t["mh"], ml)
    cont = '<div class="gc"><section class="gc-sec gc-dark" id="contatti"><div class="gc-wrap"><p class="gc-eyebrow">%s</p><h2 class="gc-h2">%s</h2><p class="gc-lead">%s</p><a class="gc-btn" href="__BASEURL__/contatti/">%s</a></div></section></div>' % (t["ke"], t["kh"], t["kl"], t["kb"])
    names = [("hero","Hero",hero),("servizi","Servizi",serv),("perche","Perche IWS",perche),("infrastruttura","Infrastruttura",infra),("metodo","Come funzionera",metodo),("contatti","Contatti",cont)]
    return [dict(id=a, nome=b, enabled=True, html=c) for a, b, c in names]
for l, p in (("it", "_data/blocks_home.json"), ("en", "_data/i18n/en/blocks_home.json")):
    with open(os.path.join(R, p), "w", encoding="utf-8", newline="\n") as f:
        json.dump(build(l), f, ensure_ascii=False, indent=2)
print("ok")
