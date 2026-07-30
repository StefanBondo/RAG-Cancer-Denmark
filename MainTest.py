# Denne fil kører chat-loopet og sender spørgsmål til LLM'en.

from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from VectorTest import god_nok_kontekst, hent_patienter, tæl_alt, tal_statistik
from VectorTekst import tal_til_tekst, tal_statistik_til_tekst, lav_kontekst, procent_til_tekst
from VectorProcent import beregn_procent
from VectorCache import hent, gem

model = OllamaLLM(model="llama3.2")

template = """
Du er assistent for et kræftpatient-datasæt.

Regler:
- Svar direkte i 1-2 korte sætninger på dansk
- Ved tal-spørgsmål: brug KUN Statistik, ignorer patientdataene
- Hvis Statistik har Svar_tal: brug KUN det tal og Filtre
- Hvis Statistik har Svar_std, Svar_median eller Svar_gennemsnit: brug KUN det tal
- Ved flest/mest/hvilke: brug KUN fordelingerne i Statistik
- Ved patientbeskrivelser: brug KUN patientdataene, opfind ikke medicinske vurderinger
- Nævn kun kræfttype hvis den står i Filtre
- Hvis Statistik har Svar_procent: skriv præcis det tal med %-tegn, fx "28,0%", brug aldrig brøker som "en tredjedel"
- Opfind ikke tal
- Hvis Statistik siger 'Ingen' eller er tom, sig at du ikke kan svare sikkert
- Svar på dansk

Relevante patientdata: {reviews}

Spørgsmål: {question}

Statistik: {statistik}
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

def vælg_type(spørgsmål):
    s = spørgsmål.lower()
    if any(x in s for x in ["procent", "andel", "hvor stor en del"]):
        return "procent"
    if any(x in s for x in ["gennemsnit", "median", "standard", "standardafvigelse", "std"]):
        return "statistik"
    if any(x in s for x in ["flest", "mest", "findes", "hvilke"]) or ("hvilken" in s and any(x in s for x in ["kræft", "region", "behandling", "stage", "køn", "datasæt"])):
        return "overblik"
    if "hvor mange" in s or "antal" in s:
        return "count"
    if any(x in s for x in ["eksempel", "beskriv", "fortæl", "patient", "case"]):
        return "patient"
    return "patient"

while True:
    print("\n\n-------------------------------")
    question = input("Stil dit spørgsmål: ")
    print("\n\n")
    if question == "q":
        break

    if not question.strip():
        continue

    #cached = hent(question)
    #if cached:
       #print(cached)
        #continue

    type = vælg_type(question)
    kontekst = "Ingen"
    if type == "statistik":
        statistik = tal_statistik_til_tekst(tal_statistik(question), question)
    elif type == "procent":
        statistik = procent_til_tekst(beregn_procent(question), question)
    elif type == "count":
        statistik = tal_til_tekst(tæl_alt(question))
    elif type == "overblik":
        statistik = tal_til_tekst(tæl_alt(question), fuld=True, spørgsmål=question)
    else:
        statistik = tal_til_tekst(tæl_alt(question))
        reviews = hent_patienter(question)
        kontekst = lav_kontekst(reviews)
        if not god_nok_kontekst(reviews):
            print("Jeg fandt ikke nok relevante patienter.")
            continue

    result = chain.invoke({"reviews": kontekst, "question": question, "statistik": statistik})
    #gem(question, result)
    print(result)
