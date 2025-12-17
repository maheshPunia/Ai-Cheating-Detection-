import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Read submissions.csv
df = pd.read_csv("../data/submissions.csv", quotechar='"', engine="python")

# TF-IDF vectorization of answers
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(df['answer_text'])

# Compute pairwise similarity
results = []
for i in range(len(df)):
    for j in range(i+1, len(df)):
        sim_score = cosine_similarity(tfidf_matrix[i], tfidf_matrix[j])[0][0] * 100
        results.append({
            "student1": df.iloc[i]['student_name'],
            "student2": df.iloc[j]['student_name'],
            "assignment_id": df.iloc[i]['assignment_id'],
            "similarity": round(sim_score, 2)
        })

# Convert to DataFrame
similarity_df = pd.DataFrame(results)

# Detect suspicious answers (threshold = 80%)
threshold = 80
similarity_df['suspicious'] = similarity_df['similarity'] >= threshold

# Print results to terminal
for index, row in similarity_df.iterrows():
    status = "Possible Cheating" if row['suspicious'] else "Normal"
    print(f"{row['student1']} <-> {row['student2']} | Similarity: {row['similarity']}% | {status}")

# Save similarity_report.csv
similarity_df.to_csv("../data/similarity_report.csv", index=False)
print("Similarity report saved at data/similarity_report.csv")
