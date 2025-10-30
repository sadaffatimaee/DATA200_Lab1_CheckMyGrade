
"""
this specific program asks the user to enter four numbers and stores them in a list 
the for loop controls the number of input which is four 

"""
#asks user to type in five numbers and then stores them in list 
num_list=[int(input("enter the numbers to print the smallest among the four "))for i in range(4)]

#initialising the variables as smallest 
smallest=num_list[1]
#loop reads and checks each elemnt in the list and if the elemnt is samller than the smallest it prints the smallest number 
for i in num_list:
    if i < smallest:
        smallest=i

print("the minimum of 4 numbers =", smallest)