'''sum=0
i=1
while i<100:
    print(i)
    sum+=i
    i+=1
print(sum)'''
password="r1234A"
enter_pass=input("enter the password")
while(enter_pass !=password):
    enter_pass=input("wrong password!try again")

print("success!you are logged in")