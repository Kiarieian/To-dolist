def task():
    tasks = []#empty list
    print("----Task Manager----")

    total_tasks =input("How Many This time: ")
    for i in range(1,total_tasks+1):
        task_name=input("Outline the task {i} :")
        tasks.append(task_name)

    print(f"Today's schedules looks like this\n {tasks}")

    while True:
        operation = int(input("Enter 1-Add\n2-Update\n3-Delete\n-4View\n5-Exit"))
        if operation == 1:
            add = input("Enter task to add:")
            tasks.append(add)
            print("Task succesfully added...✅")
        elif operation == 2:
            update_val = ("Enter the name of the task to update: ")
            if update_val in tasks:
                up = input("Enter new task: ")
                ind = tasks.index(update_val)
                tasks[ind]=up
                print("Task updated✅")
        elif operation == 3:
            del_val = input("Which task do we delete: ")
            if del_val in tasks:
                ind = tasks.index(del_val)
                del task(ind)
                print(f"Task {del_val} has been deleted...")
        elif operation == 4:
            print(f"Total tasks = {tasks}")

        elif operation == 5:
            print("Closing the program....")
            break
        else:
            print("Invalid input") 

        
task()        

