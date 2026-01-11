animals = ["turtle", "dog"]
adjectives = ["a", "b", "c"]
out_list = []


if animals == [] or adjectives == []:

    print(f"Error occurred")
    raise ValueError

for animal in animals:
    for adjective in adjectives:
        out_list.append(animal)
        out_list.append(adjective)

print(out_list)