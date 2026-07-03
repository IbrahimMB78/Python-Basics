with open("data.txt","w") as file:
    file.write("Hello!,This is my first file i am ibrahim")

with open("data.txt","a") as file:
    file.write("\nThis ia additonal text")

with open("data.txt","r") as file:
    content=file.read()
print(content)


name=input("Enter your name:")
age=(input("Enter your age:"))
with open("info.txt","a") as file:
    file.write(f"name: {name}\n")
    file.write(f"age: {age}\n")
with open("info.txt","r") as file:
    data=file.read()
print("\n",data)    


