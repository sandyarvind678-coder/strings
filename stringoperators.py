# == operators--comparing two strings and return once if true
# str=input("enter any string")
#
# if str=="value":
#     print("done")
# else:
    # print("not done")


#!= not equal operators-- comparing two strings and return once if false
# str=input("enter any string")
#
# if str!="value":
#     print("done")
# else:
#     print("not done")

# Membership operators
# in operator-- comparing two strings and return once if first variable contains second variable

# str=input("enter any string")
#
# if str in "value":
#     print("done")
# else:
#     print("not done")


# Not in operator-- comparing two strings and return once if first variable contains second variable

# str=input("enter any string")
#
# if str not in "value":
#     print("done")
# else:
#     print("not done")

# Escape sequence operator
#\n- enter words in new line
#\"samplecase\"--allow double quotes inside string

# st= "why everyone is looking \"at\" me! and print this statement in new line\n\" you have little idea about it!\""
# print(st)

# String formatting operators(%d- decimal, %c- character, %s-strings, %f-float)-- it is used to format a string
# f string operator
sttt= "arv"
age= 26
designation= 22.55321
# print(f"my name is : {sttt} and my age is {age} and my floating value is :{designation:.2f}")
print("my name is {} and my age is {} and my designation is {}".format(sttt, age, designation))
#we can use index also
print("my name is {1} and my age is {2}".format(sttt, age, designation))



