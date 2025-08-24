def squareTime(n):
    iteration = 0
    sum = 0
    for i in range (1, n+1):
        for j in range(1,n+1):
            iteration +=1
            sum +=1
    print(f"When n = {n} the sum = {sum} and the number of iteration = {iteration}")


squareTime(2)
squareTime(3)
squareTime(4)
squareTime(10)
squareTime(500)

print(f"It takes time to get executed based on the input  size. the bigger the size of the input is, it will take exponentially more time  to  get executed. So the time complexity is = 0(n^2)")
squareTime(50000000)