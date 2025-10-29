from rapidfuzz import process, fuzz
from sentence_transformers import SentenceTransformer, util

# Step 1: Data
names = [
    "Geetha", "Gita", "Gitu", "Geeta", "Githa", "Sita", "Seetha", "Sheetal", "Sunita", "Suneetha",
    "Anita", "Anitha", "Deepa", "Deepika", "Deepti", "Diya", "Divya", "Devika", "Diksha", "Dipti",
    "Rita", "Reeta", "Ritu", "Rajita", "Rachita", "Meeta", "Mita", "Mithila", "Nita", "Nitha"
]

# Step 2: Fuzzy Matching
def fuzzy_match(input_name, names_list):
    matches = process.extract(input_name, names_list, scorer=fuzz.token_sort_ratio, limit=5)
    return matches

# Step 3: Semantic Matching (optional upgrade)
def semantic_match(input_name, names_list):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    embeddings = model.encode(names_list)
    input_emb = model.encode([input_name])
    scores = util.cos_sim(input_emb, embeddings)[0]
    ranked = sorted(zip(names_list, scores.tolist()), key=lambda x: x[1], reverse=True)
    return ranked[:5]
