import re
import pandas as pd

# Function to clean text
def clean_text(text):
    text = text.lower()  # lowercase
    text = re.sub(r"\s+", " ", text)  # extra spaces remove
    text = re.sub(r"[^a-z0-9\s.,]", "", text)  # special characters remove
    return text.strip()

if __name__ == "__main__":
    # Load original data
    df = pd.read_csv("../data/submissions.csv")

    # Apply cleaning
    df["cleaned_text"] = df["answer_text"].apply(clean_text)

    # Save cleaned data
    df.to_csv("../data/submissions_cleaned.csv", index=False)

    print("✅ Preprocessing done! Cleaned file saved at data/submissions_cleaned.csv")
