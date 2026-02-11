time= input("enter 24 h clock")
parts= time.split(":")
hours = int(parts[0])
min = int(parts[1])
if hours>12:
    Display_tim = hours - 12
    tim_per = "PM"
elif hours==00:
    Display_tim = 12
    tim_per="AM"
else:
     Display_tim = hours
      tim_per="AM"
print(f"{Display_tim} : {min}{tim_per}")
