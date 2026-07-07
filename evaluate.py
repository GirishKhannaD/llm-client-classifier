import csv
import os
from openai import OpenAI 


client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

correct = 0
total = 0

with open("dataset.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        text = row["text"]
        expected = row["label"].strip()

        result = client.chat.completions.create(
            model = "gpt-4o",
            messages=[{"role": "system", "content": "classify the client response as exactly one of: Interested, Not Interested, Uncertain, Irrelevant. Reply with only that label, nothing else"},
                      {"role": "user", "content": text}
                      ]
        )

        predicted = result.choices[0].message.content.strip()
        match = predicted == expected
        if match:
            correct += 1
        total += 1
        print(f"text: {text[:50]}...")
        print(f"Expected: {expected} | Predicted: {predicted} | {'CORRECT' if match else 'WRONG'}")
        print()

print(f"Accuracy: {correct}/{total} = {round(correct/total*100)}%")