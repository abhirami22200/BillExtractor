import os
import json

from models import extract_openai
from models import extract_gemini

images = os.listdir("dataset")

openai_results = {}

gemini_results = {}

for image in images:

    path = f"dataset/{image}"

    print(image)

    openai_results[image] = extract_openai(path)

    gemini_results[image] = extract_gemini(path)

json.dump(
    openai_results,
    open("outputs/openai_results.json","w"),
    indent=4
)

json.dump(
    gemini_results,
    open("outputs/gemini_results.json","w"),
    indent=4
)