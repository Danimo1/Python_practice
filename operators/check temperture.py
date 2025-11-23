client = int(input("temperatures:"))

if client >= 30:
    print("Too hot")

elif client >= 20 and client < 30:
    print("Warm")

elif client >= 10 and client < 20:
    print("cold")

else:
    print("cold") 
