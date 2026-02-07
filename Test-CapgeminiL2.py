import pandas as pd

data = {
    "name": ["Shobana", "Ram"],
    "age": [25, 30],
    "city": ["Chennai", "Bangalore"]
}

df = pd.DataFrame(data)
df.to_csv("output.csv", index=False)


L1 = [1, 2, 3]
a = (1, 2, L1, 3)
print(a)

L1.append(4)
print(L1)
print(a)
