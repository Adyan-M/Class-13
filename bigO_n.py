def sum_number(n):
    iteration = 0
    sum = 0
    for i in range(1,n+1):
        sum += i
        iteration += 1
    print(f"Total iteration taken by the code to add numbers upto {n} iteration = {iteration} and sum = {sum}")

sum_number(2)
sum_number(20)
sum_number(200)
sum_number(50000000)
print(f"It takes time to get executed based on the input size. The  bigger the size of the input is, it will take more time to get executed.So the time complexity is = 0(n)")
