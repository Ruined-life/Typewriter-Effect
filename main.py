import time


message = input("Enter a message: ")

for index, letter in enumerate(message):
    print(f"{letter}", end="", flush=True)
    time.sleep(0.03)
    if letter == ".":
        time.sleep(1)
    elif letter == ",":
        time.sleep(0.5)  
    elif letter == "!":
        time.sleep(1)   
    elif letter == ":":
        time.sleep(1)   
    elif letter == ";":
        time.sleep(0.5)     
    elif letter == "?":
        time.sleep(1)        
   