# RAG Cancer Denmark

Lokal RAG-chatbot der besvarer spørgsmål om et dansk kræftpatient-datasæt.  
Kombinerer **statistik (pandas)** med **vektor-søgning (Chroma + Ollama embeddings)** og svarer på dansk via **Llama 3.2**.

## Hvad kan den?

Stil spørgsmål i terminalen, fx:

- Hvor mange brystkræftpatienter er der?
- Hvad er gennemsnitsalderen for mænd i Hovedstaden?
- Hvor stor en procent har lungekræft?
- Hvilken region har flest patienter?
- Beskriv en patient med stage 3

Skriv `q` for at afslutte.

## Sådan virker det

1. Spørgsmålet klassificeres (antal, procent, statistik, overblik eller patient).
2. Pandas filtrerer og beregner tal direkte fra CSV.
3. Ved patientspørgsmål hentes relevante cases via Chroma similarity search.
4. Llama 3.2 får tallene/konteksten og svarer kort på dansk.

## Projektstruktur

| Fil | Formål |
|---|---|
| `MainTest.py` | Chat-loop + LLM-prompt |
| `VectorTest.py` | Indlæsning, Chroma, filtrering, statistik |
| `VectorTekst.py` | Laver tal/patientdata om til tekst til LLM |
| `VectorProcent.py` | Procentberegning |
| `VectorConfig.py` | Danske søgeord → filtre (kræfttype, region, køn, osv.) |
| `VectorCache.py` | Simpel spørgsmål/svar-cache (kan aktiveres) |
| `cancer_data_denmark.csv` | Datasæt (~3000 patienter) |

## Krav

- Python 3.10+
- [Ollama](https://ollama.com/) installeret og kørende
- Modeller:
  ```bash
  ollama pull llama3.2
  ollama pull mxbai-embed-large
