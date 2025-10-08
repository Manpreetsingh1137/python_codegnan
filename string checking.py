print("Codegnan".islower())
print("Codegnan".isupper())
print("Codegnan".isalpha())
print("1234".isalnum())
print("Codegnan".istitle())
print("Codegnan1234".isdigit())


#Menber ship operators
# in , not in

print("s" in "manpreet")
print("s" not in "singh")



# string comparision

s1 = "abcd"
s2 = "abcde"
print(s1==s2)#False
print(s1>s2) #checks the length
print(s1<s2) #checks the length
print("ABC" < "abc")

s1="abc"
s2="abc"
print(id(s1),id(s2))
if id(s1)==id(s2):
    print("yes")


  # Replace

    s= "Codegnan"
    print(s.replace('n', 'z'))# it replace the old string to the new sub string
    print(len(s))
    print(max(s))
    print(min(s))      

