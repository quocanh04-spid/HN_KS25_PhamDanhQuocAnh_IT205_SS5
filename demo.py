height = int(input("nhập heiht"))
for i in range (1 , height + 1) :
    for j in range(height +1 - i) :
        print("*" , end = "")
    print()