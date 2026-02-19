#String methods

#strip only remove leading and trailing spaces
sttf= " data will come for sure  "
print(sttf.strip())
sttf= "##data will come for sure##"
print(sttf.strip('#'))

#lstrip- only removing leading whitespaces
sttf= "##data will come for sure##"
print(sttf.lstrip('#'))

#rstrip- only removing trailing whitespaces
sttf= "##data will come for sure##"
print(sttf.rstrip("#"))

#Split method- split our sentence to list
swe= " why you shouldn't come to out office? i don't have any interest to come, kindly don't force me"
print(swe.split("?"))

#rsplit- split from right side to left
swe= " why you shouldn't come to out office? you don't have any interest to come?, kindly don't force me"
print(swe.rsplit("?",maxsplit=1))

#Join methods- combine the words and form a sentence
swe=['a','b','c','d','e','f','g','h']
print("".join(swe))

#Replace methods- replace our old value
fde= "i like apple apple apple"
print(fde.replace("apple","mango"))
print(fde.replace("apple","mango",2))

#upper and lowermethod
fdf= "33Why they are going to the wall?"
print(fdf.upper())
print(fdf.lower())

#captialize method- first character is upper case and rest is lowercase
fsf= "nope they are going?"
print(fsf.capitalize())
# in this case capitalize won't work because first character is number
#if number, symbol apart from character anything coming captilaize won't work'
gfg="33they are going?"
print(gfg.capitalize())

#isupper- returns output only if input is true
gfg="they are going?"
print(gfg.isupper())

#islower- returns output only if input is true
gfg="They are going?"
print(gfg.islower())

#isalpha- only returns output if input is character only(not even allowing whitespace)
gfg="They are going?"
print(gfg.isalpha())
gfg="2Theyaregoing?"
print(gfg.isalpha())

gfg="Theyaregoing"
print(gfg.isalpha())


#isnum- only returns output if input is numeric only(not even allowing whitespace)
gfg="222They are going?"
print(gfg.isnumeric())
gfg="2?"
print(gfg.isnumeric())

gfw="222343"
print(gfw.isnumeric())

#isnum- only returns output if input is numeric only(not even allowing whitespace)

gfe="222They are going"
print(gfe.isalnum())

gfe="Theyaregoing22"
print(gfe.isalnum())

#count-- it will count the characters in the sentence
cnt= "life will be miracle for everyone and life is a precious thing to enjoy"
print(cnt.count("e"))

#find-- it will count the index the first occurence of the substring characters in the sentence
cnt= "life will be miracle for everyone and life is a precious thing to enjoy"
#eventhough you are giving sentence it will consider and return the first character index
#miracle- m is 13th index so it considered "m" point index only
print(cnt.find("miracle"))



#rfind-- it will count the index the last occurence of the substring characters in the sentence
cnt= "life will be miracle for everyone and life is a precious and miracle thing to enjoy"
#eventhough you are giving sentence it will consider and return the last character index
print(cnt.rfind("miracle"))
print(cnt.rfind("e"))


#NOTE: Both INDEX and Find doing same functionalites no differences
#if we use find, eventhough search character is not found, it will return -1 not error
#if we use index, eventhough search character is not found, it will return error


#index-- it will count the index the first occurence of the substring characters in the sentence
cnt= "life will be miracle for everyone and life is a precious and miracle thing to enjoy"
#eventhough you are giving sentence it will consider and return the first character index
#miracle- m is 13th index so it considered "m" point index only
print(cnt.index("miracle"))
print(cnt.rindex("miracle"))

#title- convert every word letter to capital
cpp= "why they are going?"
print(cpp.title())