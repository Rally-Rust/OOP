

def recurv(input_list,total,even_num):
    num = input_list.pop(0)
    if len(input_list) == 0:
        if total:
            return total / even_num
        else:
            return 0
    elif num % 2 == 0 and num > 0:
        even_num += 1
        total += num
        return recurv(input_list,total,even_num)

    return recurv(input_list, total, even_num)


def main():
    num_list = [] 
    input_list = [3,-1,0]
    number = recurv(input_list,0,0)

    print(number)



if __name__ == "__main__":
    main()