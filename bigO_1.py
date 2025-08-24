def sum_number(n):
    iteration = 0
    print(f"The sum upto number entered by the user is:")
    sum = n*(n+1)/2
    iteration += 1

    print(f"When the data/inputis= {n}, total number of iteration is = {iteration}")
sum_number(5)
sum_number(200)
sum_number(50000000)
print(f"It does not take longer time to get executed if the input is wayy bigggeeer.It always takes very little and constant amount of time. So the time complexity = 0(1)")