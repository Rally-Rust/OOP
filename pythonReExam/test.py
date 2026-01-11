def main():
    animal = input("Please input animal: ")
    list_of_animals = []
    
    while animal.lower() != "exit":
        if animal == "":
            print("Please enter valid name")
        elif animal in list_of_animals:
            print(f"'{animal}' is already in the list")
        else:
            list_of_animals.append(animal)
        
        animal = input("Please input animal: ")
    
    print("Your list of animals:", list_of_animals)

if __name__ == "__main__":
    main()