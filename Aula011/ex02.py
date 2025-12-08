def triangular(num):
    for i in range(1, num+1):
        for j in range(i):
            print(j+1, end=" ")
        print()

triangular(int(input("Informe algum número: ")))
