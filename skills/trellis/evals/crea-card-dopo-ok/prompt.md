---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Metti queste storie su Trello, board «TEST Claude · prova skill Trello (da eliminare)», lista «Prova A». Ho già visto l'elenco: ok, creale pure. Le etichette per ora non ci sono, procedi senza.

# Epica · Amministrazione e magazzino scaricano da soli gli ordini in Excel

## 1. Esportare gli ordini in Excel
Come addetto dell'amministrazione o del magazzino, voglio scaricare gli ordini in Excel dalla pagina Ordini, per [perché: DA DEFINIRE].
Criteri:
- Dato che sono nella pagina Ordini con il ruolo amministrazione o magazzino, quando premo Esporta, allora scarico un file .xlsx con una riga per ogni ordine.
- Dato che ho scaricato il file, quando lo apro, allora ha le colonne numero ordine, cliente, data, importo, stato.
- Dato che sono un commerciale, quando apro la pagina Ordini, allora non vedo il pulsante Esporta.
- Dato che ci sono 50.000 ordini, quando premo Esporta, allora il file arriva entro [DA DEFINIRE] secondi.
Da dove: «L'export lo prendo io» (1:42); «I commerciali no» (3:17)
Domande aperte: "veloce" quanto? (2:48)

## 2. Scaricare solo gli ordini di un periodo
Come addetto dell'amministrazione o del magazzino, voglio scegliere un intervallo di date prima dell'export, per [perché: DA DEFINIRE].
Criteri:
- Dato che sono nella pagina Ordini, quando scelgo un intervallo e premo Esporta, allora il file contiene solo gli ordini con la [data dell'ordine o di spedizione: DA DEFINIRE] nell'intervallo.
- Dato che ho esportato con un filtro, quando apro il file, allora ha le stesse colonne della storia 1.
Dipende da: 1. Esportare gli ordini in Excel; la risposta di Urgenza su quale data usare
Da dove: «prima facciamo l'export, poi il filtro» (4:18)
Domande aperte: data dell'ordine o di spedizione? Decide Urgenza.

## 3. Avere i resi nel file · nuova richiesta
Come [ruolo: DA DEFINIRE], voglio vedere nel file anche gli ordini resi con la data del reso, per [perché: DA DEFINIRE].
Criteri:
- Dato che un ordine è stato reso, quando premo Esporta, allora nel file quell'ordine compare come reso, con la data del reso.
- Dato che un ordine non è stato reso, quando premo Esporta, allora non ha nessuna data di reso.
Dipende da: 1. Esportare gli ordini in Excel
Da dove: «servirebbero anche i resi» (5:59)
Domande aperte: dove sono i resi nel database?

## Attività, non storie
- Urgenza · mandare il file d'esempio · lun 23/11, pomeriggio
- Urgenza · chiedere al loro IT l'accesso all'ambiente di test per Bruno · DA DEFINIRE

