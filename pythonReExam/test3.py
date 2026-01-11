
def main():

    input_animal = ""
    animal_list = []
    
    while input_animal != "exit":
        input_animal = input("please enter animal")
        if input_animal in animal_list:
            print("new animal please")
        elif input_animal == "exit":
            print(f"time to exit then", animal_list)
        else:
            animal_list.append(input_animal)


if __name__ == "__main__":
    main()