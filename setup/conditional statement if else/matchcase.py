a = int(input("enter any number between 1-10:"))

match a:
    case 1:
        print("you won ludo")
    case 3:
         print("you won mobile")
    case 6:
         print("you won laptop")
    case _:
         print("better luck next time")