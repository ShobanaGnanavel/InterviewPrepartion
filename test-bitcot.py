result = {}

data = [
    ("India", "Tamil Nadu", "Chennai"),
    ("India", "Karnataka", "Bangalore"),
    ("India", "Tamil Nadu", "Thiruvallur"),
    ("USA", "California", "San Diego")
]
for country, state, city in data:
    if country not in result:
        result[country] = {}

    if state not in result[country]:
        result[country][state] = []
    
    result[country][state].append(city)



# for country, state, city in data:
#     result.setdefault(country, {}).setdefault(state, []).append(city)

print(result)