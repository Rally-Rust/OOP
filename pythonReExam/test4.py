
def main():
    animals = []
    adjectives = ["smart", "needy", "playful"]
    output_list = []

    try:
        for animal in animals:
            for adjective in adjectives:
                output_list.append(animal + " " + adjective)
        
        print(output_list)
    except:
        print("list cant be empty")
        raise ValueError
    

if __name__ == "__main__":
    main()