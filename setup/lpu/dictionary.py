'''original_dict ={ "name":"ravi",
                "AGE":21,
                "mobile":"258459"
                }
inverted_dict={}
an =0
key_list =list(original_dict.keys())
value_list=list(original_dict.values())
while an < len(key_list):
    inverted_dict[value_list[an]]=key_list[an]
    an =an+1
print(inverted_dict)'''

'''contact = {"Ravi":"7004536258"}
while True: 
    user_cmd=name=str(input("enter \n1.create \n2.delete \n3.search \n4.view "))
    if user_cmd==1:
        name =input("enter name")
        phone=input("enter phone number")
        contact[name]=phone
    elif user_cmd==2:
        delete_contact=input("enter delete contact name: ")
        contact.pop(delete_contact)
    elif user_cmd==3:
        search_contact=input("enter the contact name you want to search:")
        if search_contact in contact:
            print(contact[search_contact])
        else:
            print("contact is not in the list")
    elif user_cmd ==4:
        print(contact)
    else:
        break'''


'''any=[1,2,3,4]
some =[any for n in any if n%2 !=0]

print(some)

an=[some for some in range(1,10) if some%2==0]
print(an)'''

user_details={"rvkumarranjan38@gmail.com":"Ravi123@"}
user_mail=input("enter your mail ID: ")
user_password=input("enter your password")
if user_mail and user_password in user_details.items():
    print(f"{user_mail}is logged in")

else:
    print(f"{user_mail}is not logged in")

    

    
