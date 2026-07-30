from VectorTest import df, filtrer_df
from VectorConfig import kolonner

def beregn_procent(spørgsmål=""):
    data, filtre = filtrer_df(spørgsmål)
    basis = df
    if " af " in spørgsmål.lower() and len(filtre) > 1:
        for kolonne, værdi in list(filtre.items())[:-1]:
            basis = basis[basis[kolonne] == værdi]
    procenter = {}
    for kolonne in kolonner:
        procenter[kolonne] = (data[kolonne].value_counts() / len(data) * 100).round(1).to_dict()
    return {
        "filtre": filtre,
        "antal": len(data),
        "total": len(df),
        "basis": len(basis),
        "andel": len(data) / len(basis) * 100,
        "procenter": procenter,
    }
