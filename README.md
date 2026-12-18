# Scuola di guida sportiva

Esercizio di Function Calling basato sul progetto dei corsi di cucina della lezione.
Il modello seleziona le funzioni, Python consulta i dati simulati e il modello formula la risposta.

## Avvio con Poetry 2 e Python 3.13

Dalla cartella del progetto, al primo avvio, esegui

```bash
poetry env use python3.13
poetry install
cp .env.example .env
```

Inserisci la tua chiave dopo OPENAI_API_KEY= nel file .env e salva. Le chiamate OpenAI richiedono credito API.

```bash
poetry run chainlit run tools/__init__.py -w
```

## Prova nella stessa chat

1. Quanto costa il corso di Drift e quanto dura?
2. Quando inizia e quanti posti ci sono?
3. Quali orari avete per un colloquio?
4. Prenota un colloquio per domani alle 10.
5. Quali orari restano?

Le date sono relative al giorno di avvio. Ogni nuova chat ripristina le disponibilità simulate.
