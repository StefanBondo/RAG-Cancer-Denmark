import json
import os

cache_fil = "spørgsmål_cache.json"
cache = json.load(open(cache_fil)) if os.path.exists(cache_fil) else {}

def hent(spørgsmål):
    return cache.get(spørgsmål.strip().lower())

def gem(spørgsmål, svar):
    cache[spørgsmål.strip().lower()] = svar
    json.dump(cache, open(cache_fil, "w"), ensure_ascii=False)
