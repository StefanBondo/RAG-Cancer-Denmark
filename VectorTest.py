from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd
from VectorConfig import kolonner, ord_map, meta_map

df = pd.read_csv("cancer_data_denmark.csv")
df["Gender"] = df["Gender"].replace({"Female": "Kvinde", "Male": "Mand"})
df = df.sample(n=200)
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

db_location = "./chrome_test3_db"

add_documents = not os.path.exists(db_location)

if add_documents:
    documents = []
    ids = []
    for i, row in df.iterrows():
        document = Document(
            page_content=f"Kræfttype: {row['Cancer_Type']}. Stage: {row['Stage']}. Region: {row['Region']}. Køn: {row['Gender']}. Alder: {row['Age']} år. Behandling: {row['Treatment_Type']}.",
            metadata={"PatientID": row["Patient_ID"], "Alder": row["Age"], "Køn": row["Gender"], "Region": row["Region"], "KræftType": row["Cancer_Type"], "Stage": row["Stage"], "Dato": row["Diagnosis_Date"], "Type": row["Treatment_Type"]},
            id=str(i)
        )
        ids.append(str(i))
        documents.append(document)

def filtrer_df(spørgsmål=""):
    filtre = {}
    s = spørgsmål.lower()
    for ord, (kolonne, værdi) in ord_map.items():
        if ord in s:
            filtre[kolonne] = værdi
    for kolonne in kolonner:
        if kolonne == "Stage":
            continue
        for værdi in df[kolonne].unique():
            v = str(værdi).lower()
            if v in s:
                filtre[kolonne] = værdi
    data = df
    for kolonne, værdi in filtre.items():
        data = data[data[kolonne] == værdi]
    return data, filtre

def hent_patienter(spørgsmål):
    _, filtre = filtrer_df(spørgsmål)
    chroma = {meta_map[k]: v for k, v in filtre.items() if k in meta_map}
    if len(chroma) > 1:
        chroma = {"$and": [{k: v} for k, v in chroma.items()]}
    if chroma:
        return vector_store.similarity_search(spørgsmål, k=5, filter=chroma)
    return retriever.invoke(spørgsmål)

def tæl_alt(spørgsmål=""):
    data, filtre = filtrer_df(spørgsmål)
    return {
        "filtre": filtre,
        "filtreret_antal": len(data),
        "total": len(df),
        "gennemsnitsalder": data["Age"].mean(),
        "Cancer_Type": data["Cancer_Type"].value_counts().to_dict(),
        "Stage": data["Stage"].value_counts().to_dict(),
        "Region": data["Region"].value_counts().to_dict(),
        "Gender": data["Gender"].value_counts().to_dict(),
        "Treatment_Type": data["Treatment_Type"].value_counts().to_dict(),
    }

def tal_statistik(spørgsmål=""):
    data, filtre = filtrer_df(spørgsmål)
    tal = data.select_dtypes(include="number")
    return {
        "filtre": filtre,
        "antal": len(data),
        "gennemsnit": tal.mean().to_dict(),
        "median": tal.median().to_dict(),
        "std": tal.std().to_dict(),
    }

def god_nok_kontekst(docs, min_antal=2):
    return len(docs) >= min_antal

vector_store = Chroma(collection_name="cancer_test", persist_directory=db_location, embedding_function=embeddings)

if add_documents:
    vector_store.add_documents(documents=documents, ids=ids)

retriever = vector_store.as_retriever(search_kwargs={"k": 5})
