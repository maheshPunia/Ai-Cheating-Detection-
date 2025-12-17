# data_collector.py
import pandas as pd

data = {
    "student_id": ["S1","S2","S3","S4"],
    "student_name": ["Aakash","Neha","Rahul","Priya"],
    "assignment_id": ["01","01","01","01"],
    "section": ["A","A","B","B"],
    "question": ["Define Artificial Intelligence."]*4,
    "answer_text": [
        "Artificial intelligence is the simulation of human intelligence by machines that are programmed to think like humans.",
        "AI is basically copying human intelligence into machines so that they can think and act like people.",
        "Artificial intelligence allows computers to perform tasks that usually require human intelligence such as problem solving and learning.",
        "AI is making machines smart so they can solve problems, learn, and behave similar to humans."
    ]
}

df = pd.DataFrame(data)
df.to_csv("../data/submissions.csv", index=False, quotechar='"')
print("sample submissions.csv created")
