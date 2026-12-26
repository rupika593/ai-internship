"""To-DO-APP"""
"""Load tasks,Save tasks,List tasks,Add tasks,Delete tasks"""
import os
file_name="tasks.txt"
def load_tasks():
    if not os.path.exists(file_name):
        return[]
    with open(file_name,"r")as file:
        return[line.strip()for line in file.readlines()]
def save_tasks(tasks):
    with open(file_name,"w")as file:
        for task in tasks:
            file.write(task+"\n")
def list_tasks(tasks):
    if not tasks:
        print("tasks were not found")
    else:
        print("Your TO-DO list")
        for index,task in enumerate(tasks,start=1):
            print(f"{index}.{task}")
def add_tasks(tasks):
    task=input("Enter your tasks(separated with commas):")
    new_task=[t.strip() for t in task.split(",")if t.strip()]
    if new_task:
        tasks.extend(new_task)
        save_tasks(tasks)
        print("your task is added")
def delete_tasks(tasks):
    list_tasks(tasks)
    if not tasks:
        return[]
    else:
        num=int(input("Enter your number"))
        try:
            if 1<=num<=len(tasks):
                save_tasks(tasks)
                removed=tasks.pop(num-1)
                print(f"{removed}")
                print("Task has deleted")
            else:
                print("enter valid number")
        except valueerror:
            print("Invalid number")
def main():
    tasks=load_tasks()
    while True:
     print("\n1-List Tasks")
     print("2-Add Tasks")
     print("3-Delete Tasks")
     print("4-Good Bye")
     ch=int(input("Enter your choice(1-4):"))
     if ch==1:
         list_tasks(tasks)
     elif ch==2:
         add_tasks(tasks)
     elif ch==3:
         delete_tasks(tasks)
     elif ch==4:
         print("GoodBye")
         break
     else:
         print("Enter valid number")
        
if __name__=="__main__":
    main()
    


            
            
        
