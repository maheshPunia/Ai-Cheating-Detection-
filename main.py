# main.py
from similarity_engine import df, df as _df  # OPTIONAL: if you refactor similarity_engine to expose tfidf & df
# simpler: we will just call check_new below

# Instead, create a small function here to check a new text without re-running whole file
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def check_new_answer(new_text, top_k=5):
    df = pd.read_csv("../data/submissions.csv", quotechar='"', engine="python")
    texts = df["answer_text"].tolist()
    texts.append(new_text)
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1,2))
    tfidf = vectorizer.fit_transform(texts)
    sims = cosine_similarity(tfidf[-1], tfidf[:-1])[0]
    matches = []
    for i, s in enumerate(sims):
        matches.append({
            "student_id": df.loc[i, "student_id"],
            "student_name": df.loc[i, "student_name"],
            "similarity": round(s*100, 2)
        })
    matches = sorted(matches, key=lambda x: x["similarity"], reverse=True)[:top_k]
    return matches

if __name__ == "__main__":
    print("Paste the answer to check (single line). Press Enter when done.")
    text = input().strip()
    matches = check_new_answer(text)
    for m in matches:
        status = "Possible Cheating" if m["similarity"] >= 80 else "Normal"
        print(f'{m["student_name"]} ({m["student_id"]}) → {m["similarity"]}% → {status}')
