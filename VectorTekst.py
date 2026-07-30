# Denne fil laver tekst til LLM'en ud fra tal og patientdata.

from VectorConfig import kolonner


def tal_til_tekst(tallene, fuld=False, spørgsmål=""):
    if tallene["filtre"]:
        filtre = ", ".join(f"{k}={v}" for k, v in tallene["filtre"].items())
        tekst = f"Svar_tal: {tallene['filtreret_antal']}\nFiltre: {filtre}\n"
        if not fuld:
            return tekst
    else:
        tekst = f"Total patienter: {tallene['total']}\n"
        tekst += f"Gennemsnitsalder: {tallene['gennemsnitsalder']:.1f} år\n"
    for kolonne in kolonner:
        tekst += f"\n{kolonne}:\n"
        for værdi, antal in tallene[kolonne].items():
            tekst += f"  {værdi}: {antal}\n"
    s = spørgsmål.lower()
    if fuld and "kræft" in s:
        tekst += f"\nAlle kræfttyper: {', '.join(tallene['Cancer_Type'].keys())}\n"
    if fuld and "region" in s and "flest" in s:
        bedst = max(tallene["Region"], key=tallene["Region"].get)
        tekst += f"\nFlest patienter: {bedst} ({tallene['Region'][bedst]})\n"
    if fuld and "behandling" in s:
        tekst += f"\nBehandlingsfordeling:\n"
        for værdi, antal in tallene["Treatment_Type"].items():
            tekst += f"  {værdi}: {antal}\n"
    return tekst


def tal_statistik_til_tekst(tallene, spørgsmål=""):
    tekst = f"Antal: {tallene['antal']}\n"
    if tallene["filtre"]:
        filtre = ", ".join(f"{k}={v}" for k, v in tallene["filtre"].items())
        tekst += f"Filtre: {filtre}\n"
    s = spørgsmål.lower()
    if any(x in s for x in ["standard", "std", "standardafvigelse"]):
        stat, stat_navn = "std", "Standardafvigelse"
    elif "median" in s:
        stat, stat_navn = "median", "Median"
    else:
        stat, stat_navn = "gennemsnit", "Gennemsnit"
    kolonne = None
    for ord, navn in {"alder": "Age", "bmi": "BMI", "overlevelse": "Survival_Months", "survival": "Survival_Months", "tumor": "Tumor_Size_cm"}.items():
        if ord in s:
            kolonne = navn
    if not kolonne:
        for navn in tallene["gennemsnit"]:
            if navn.lower() in s:
                kolonne = navn
    if kolonne and kolonne in tallene[stat]:
        tekst += f"Svar_{stat}: {tallene[stat][kolonne]:.2f}\n"
        tekst += f"Kolonne: {kolonne}\n"
        tekst += f"Type: {stat_navn}\n"
        return tekst
    tekst += f"\n{stat_navn}:\n"
    for navn, værdi in tallene[stat].items():
        tekst += f"  {navn}: {værdi:.2f}\n"
    return tekst


def procent_til_tekst(tallene, spørgsmål=""):
    if tallene["filtre"]:
        filtre = ", ".join(f"{k}={v}" for k, v in tallene["filtre"].items())
        tekst = f"Svar_procent: {tallene['andel']:.1f}%\n"
        tekst += f"Skriv: {tallene['andel']:.1f}% i svaret\n"
        tekst += f"Antal: {tallene['antal']}\n"
        tekst += f"Basis: {tallene['basis']}\n"
        tekst += f"Filtre: {filtre}\n"
        return tekst
    tekst = f"Total patienter: {tallene['total']}\n"
    for kolonne in kolonner:
        tekst += f"\n{kolonne}:\n"
        for værdi, pct in tallene["procenter"][kolonne].items():
            tekst += f"  {værdi}: {pct:.1f}%\n"
    return tekst


def lav_kontekst(reviews):
    tekst = ""
    for i, doc in enumerate(reviews, 1):
        tekst += f"Patient {i}: {doc.page_content}\n"
    return tekst
