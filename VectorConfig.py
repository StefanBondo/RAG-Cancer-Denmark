# Denne fil indeholder konfiguration til filtrering og metadata.

kolonner = ["Cancer_Type", "Stage", "Region", "Gender", "Treatment_Type"]

ord_map = {
    "hud": ("Cancer_Type", "Skin"),
    "bryst": ("Cancer_Type", "Breast"),
    "lunge": ("Cancer_Type", "Lung"),
    "prostata": ("Cancer_Type", "Prostate"),
    "tykktarm": ("Cancer_Type", "Colon"),
    "leukæmi": ("Cancer_Type", "Leukemia"),
    "kvinde": ("Gender", "Kvinde"),
    "kvinder": ("Gender", "Kvinde"),
    "mand": ("Gender", "Mand"),
    "mænd": ("Gender", "Mand"),
    "hovedstaden": ("Region", "Hovedstaden"),
    "københavn": ("Region", "Hovedstaden"),
    "midtjylland": ("Region", "Midtjylland"),
    "aarhus": ("Region", "Midtjylland"),
    "nordjylland": ("Region", "Nordjylland"),
    "aalborg": ("Region", "Nordjylland"),
    "sjælland": ("Region", "Sjælland"),
    "syddanmark": ("Region", "Syddanmark"),
    "odense": ("Region", "Syddanmark"),
    "kemoterapi": ("Treatment_Type", "Chemotherapy"),
    "stråling": ("Treatment_Type", "Radiation"),
    "kirurgi": ("Treatment_Type", "Surgery"),
    "hormon": ("Treatment_Type", "Hormone Therapy"),
    "immunterapi": ("Treatment_Type", "Immunotherapy"),
    "stage 1": ("Stage", "I"),
    "stage 2": ("Stage", "II"),
    "stage 3": ("Stage", "III"),
    "stage 4": ("Stage", "IV"),
    "stadium 1": ("Stage", "I"),
    "stadium 2": ("Stage", "II"),
    "stadium 3": ("Stage", "III"),
    "stadium 4": ("Stage", "IV"),
}

meta_map = {
    "Cancer_Type": "KræftType",
    "Gender": "Køn",
    "Treatment_Type": "Type",
    "Region": "Region",
    "Stage": "Stage",
}
