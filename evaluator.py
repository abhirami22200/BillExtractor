import json
import pandas as pd

gt = json.load(open("ground_truth.json"))

pred = json.load(open("outputs/openai_results.json"))

rows = []

for bill in gt:

    total = len(gt[bill])

    correct = 0

    for key in gt[bill]:

        if str(gt[bill][key]).lower() == str(pred[bill].get(key)).lower():

            correct += 1

    rows.append({
        "bill":bill,
        "accuracy":correct/total
    })

df = pd.DataFrame(rows)

print(df)

print(df.accuracy.mean())

df.to_csv("outputs/evaluation.csv",index=False)