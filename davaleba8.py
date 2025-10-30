


# # დავალება 8.1
# def fiboncahi(n):
#     n1, n2 = 1, 1
#     s = 0

#     if n == 1 or n ==2:
#         return(1)
#     else:
#         for i in range(3, n+1):
#             s = n1 + n2 
#             n1 = n2
#             n2 = s
#         return(s)

# # დავალება 8.2
# def isanagram(str1, str2):
#     if len(str1) != len(str2):
#         return(0)
#     else:
#         list1 = list(str1)
#         list2 = list(str2)
#         list1.sort()
#         list2.sort()

#         print(list1)
#         print(list2)
#         for i in range(0, len(list1)):
#             if list1[i] != list2[i]:
#                 return(0)
#         return(1)

# # დავალება 8.3
# def factorial(n):
#     fact = 1
#     for i in range(1, n+1):
#         fact *= i
#     return(fact)

# დავალება 8.4
def findsymbol(text, symbol):

    return(text.count(symbol))
    

print(findsymbol("shota sss", "s"))
# print(factorial(3))
# print (isanagram("agaz", "aagx"))
# print(fiboncahi(6))        