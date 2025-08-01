tasks = []

while True:
  print("==== To-Do List App ====")
  print("1. Add task")
  print("2.View task")
  print("3. Delete task")
  print("4. Exit")

  choice = int(input("Enter your choice: "))

  if choice == 1:
    option = int(input("How many tasks do you want to enter? "))
    for i in range(option):
        add = str(input("Enter a task: "))
        tasks.append(add)
    print("Task added!")
  elif choice == 2:
    if tasks == []:
        print("No tasks found")
    else:
        print("Your Tasks:")
        for i, task in enumerate(tasks, start=1): #Show tasks with numbers
            print(f"{i}. {task}")
  elif choice == 3:
    delete = int(input("Enter the task number to delete: "))
    if 1 <= delete <= len(tasks):
        removed = tasks.pop(delete - 1) #Removes the task from the list 
        print(f"Task '{removed}' deleted!")
    else:
        print("Invalid task number.")
  elif choice == 4:
    print("All done!")
    break
  else:
    print("Invaild choice")
