# numbers = [12, 7, 8, 15, 20, 31, 40]
# for i in numbers:
#     if i%2 == 0:
#         print(i)
#
#


# for i in range(1,21):
#     print(i)

# sum=0
# for  i in range(1,51):
#     sum=sum+i
# print(sum)

# numbers = [12, 45, 23, 67, 34]
# largest_number=12
# for i in numbers:
#     if i>largest_number:
#         largest_number=i
# print(largest_number)

# numbers = [10, 15, 22, 33, 40, 51]
# even_count=0
# odd_count=0
# for i in numbers:
#     if i %2==0:
#         even_count+=1
#     else:
#         odd_count+=1
# print(even_count)
# print(odd_count)

#
# numbers = [10, 25, 40, 15, 30]
# largest=0
# second_largest=0
# for i in numbers:
#     if i>largest:
#         second_largest=largest
#         largest = i
#     else:
#         if i>second_largest:
#             second_largest=i
# print(second_largest)

# numbers = [10,20,30,40,50]
# for i in range(4,-1,-1):
#     print(numbers[i])



# numbers = [10, 25, 40, 15, 30]
# for i in range(4,-1,-1):
#     print(numbers[i])

# numbers = [1, 2, 3, 2, 4, 1, 5]
# seen=[]
# for i in numbers:
#     if i  not in seen:
#         seen.append(i)
# print(seen)


# numbers = [5, 10, 15, 20, 25]
# target = 20
# if target in numbers:
#     print(f"{target} is present in the list")
# else:
#     print(f"{target} is not present in the list")


# numbers = [1, 2, 2, 3, 3, 3, 4]
# # frequency = {}
# #
# # for i in numbers:
# #     if i in frequency:
# #         frequency[i] += 1
# #     else:
# #         frequency[i] = 1
# #
# # for key,value in frequency.items():
# #     print(key,"occurs",value,"times")


# numbers = [1, 2, 2, 3, 3, 3, 4]
# frequency = {}
#
# for i in numbers:
#     if i in frequency:
#         frequency[i] += 1
#     else:
#         frequency[i] = 1
#
# for key in frequency:
#     print(key,"occurs",frequency[key], "times")



# name="akash"
# age=20
# print(f"my name is {name}\n my age is {age}")
# number=int(input("enter a number:"))
# double=number*2
# print(f"double number is {double}")


# celsius=float(input("enter a celsius temperature:"))
# fahrenheit=(celsius*9/5)+32
# kelvin=(celsius+273.15)
# print(f"temperature in fahrenheit :{fahrenheit} \n temperature in kelvin :{kelvin}")


# l1=[3,4,5,6,7]
# product=1
# sum=0
# for i in l1:
#     product=product*i
#     sum=sum+i
# print(product)
# print(sum)
# substract=product-sum
# print(substract)


#
# l1=[2,5,7,8,6]
# l1.append(1)
# print("adding 1 at last osition",l1)
# l1.insert(1,3)
# print("inserting a 3 in 1 st position",l1)
# l2=[5,2,3]
# l1.extend(l2)
# print("extending a list",l1)
# l1.remove(8)
# print("removing 8 from list",l1)
# l1.pop()
# print("removing last element",l1)


# student_name=input("Enter your name: ")
# print(f"my name is :{student_name}")
# a=25
# b=15
# sum=a+b
# print(sum)
#
# college=input("enter your college: ")
# semister=int(input("enter your semister: "))
# print(f"my college name is:{college} \n my semister is:{semister}")


# number=int(input("enter a number:"))
# if number%2==0:
#     print("even")
# else:
#     print("odd")
#
#
# number=int(input("enter a number:"))
# if number>0:
#      print("positive number")
# elif number<0:
#      print("negative number")
# else:
#       print("zero")

# marks=int(input("enter your marks:"))
# if marks>=35:
#     print("Pass")
# else:
#     print("Fail")


# n1=int(input("enter the first number"))
# n2=int(input("enter the second number"))
# if n1>n2:
#     print("n1 is greater than n2")
# elif n1<n2:
#     print("n1 is less than n2")
# else:
#     print("n1 is equal to n2")


# age=int(input("enter your age:"))
# if age>=18:
#     print("eligible to vote")
# else:
#     print("not eligible to vote")



# number=int(input("Enter a number: "))
# if number%3==0:
#     print("divisible by 3")
# else:
#     print("not divisible by 3")



# n1=int(input("enter the first number"))
# n2=int(input("enter the second number"))
# n3=int(input("enter the third number"))
# if n1>n2 and n1>n3:
#     print("n1 is greater than n2 and n3.")
# elif  n2>n1 and n2>n3:
#     print("n2 is greater than n1 and n3.")
# else:
#     print("n3 is greater than n1 and n2.")

#
# marks=int(input("enter your marks:"))
# if marks>=90 and marks<=100:
#      print("grade A")
# elif marks>=75 and marks<=89:
#      print("grade B")
# elif marks>=60 and marks<=74:
#      print("grade C")
# elif marks>=35 and marks<=59:
#      print("grade D")
# elif marks>100 and marks<=0:
#      print("Invalid choice")
# else:
#     print("fail")


# nums=[2,4,6,7,8]
# for n in nums:
#      if n%2==0:
#           nums.remove(n)
# print(nums)





