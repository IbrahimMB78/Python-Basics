def add_task(task):
    with open ("tasks.txt","a", encoding="utf-8") as file:
        file.write(f"[ ] {task}\n")

def view_tasks():
    with open ("tasks.txt","r", encoding="utf-8") as file:
        lines = file.readlines()
        for index, line in enumerate(lines,1):
            print(f"{index}. {line}")

def complete_task(task_number):
    with open("tasks.txt","r", encoding="utf-8") as file:
        lines = file.readlines()
    lines[task_number - 1] = lines[task_number - 1].replace("[ ]", "[✓]")

    with open("tasks.txt","w", encoding="utf-8") as file:
        file.writelines(lines)

def delete_task(task_number):
    with open("tasks.txt","r", encoding="utf-8") as file:
        lines = file.readlines()
    lines.pop(task_number - 1)

    with open("tasks.txt","w", encoding="utf-8") as file:
        file.writelines(lines)

def main():
    while True:
        print("===TO-DO LIST===")
        print("1. Add task")
        print("2. View tasks")
        print("3. Mark task complete")  
        print("4.Delete task")
        print("5.Exit") 
        choice = input("Enter your choice:")

        if choice == "1":
            task = input("Enter your task:")
            add_task(task) 
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            view_tasks()
            task_number = int(input("Enter the Task Number to Mark as Complete:"))
            complete_task(task_number)
        elif choice == "4":
            view_tasks()
            task_number = int(input("Enter the Task Number to Delete:"))
            delete_task(task_number)
        elif choice == "5":
            print("Thank You Amigo")
            break        

main()
        