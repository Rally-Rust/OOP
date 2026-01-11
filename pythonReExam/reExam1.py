def function_a(heroes, hero_a, hero_b):
    for i in range(len(heroes)):
        hero_name = heroes[i]
        if hero_name == hero_a:
            heroes[i] = ""

    heroes[-1] = hero_b
    print("A has ", len(heroes), " heroes: ", heroes)

def function_b(x, y):
    z = 10

    if y % 2 != 0:
        z = x
        x = y
        y = z
    if x > y:
        x += y
    else:
        y += x

    function_c(z)
    print("B: x =", x)
    print("B: y =", y)
    print("B: z =", z)

counter = 4
def function_c(counter):
    counter = counter + 5
    result = ""
    for i in range(counter, 1, -1):
        result = result + str(i) + " "

    print("C: result =", result)
    print("C: counter =", counter)

def main():
    names = ["Storm", "Batman", "Wolverine", "Batman", "Spider-Man"]
    function_a(names, "Batman", "Rogue")

    x = int(len(names) / 2)
    y = len(names[0])
    function_b(x, y)

    print("Main: names =", names)
    print("Main: counter =", counter)
    function_a(names, "Cyclops", "Hawkeye")

    x = 3
    y = 3
    function_b(x, y)
    print("Main: ", x+y+counter)

if __name__ == "__main__":
    main()