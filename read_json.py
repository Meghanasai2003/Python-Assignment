import json

with open("data.json", "r") as file:
    data = json.load(file)

print("JSON File Contents")
print("------------------")

for key, value in data.items():
    print(f"{key}: {value}")
