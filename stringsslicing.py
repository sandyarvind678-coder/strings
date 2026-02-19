stt= "data"
print(len(stt))
print(stt[0:27:3])
print(stt[0::3])
print(stt[:27:2])
#reverse a string completely
print(stt[::-1])
#reverse a string based on our requirement
input= "value" #i want to reverse last tree letters only
reverse=""
#print(input[4:1:-1])
#reverse a string using loops
for i in input:
    reverse=i+reverse
print(reverse)