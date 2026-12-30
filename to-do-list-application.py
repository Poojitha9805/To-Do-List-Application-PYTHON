# Initialize the main data structure (the list to hold tasks)
tasks=[]
#To-Do List Manager
# The main loop
while True:
    print("\n---To-Do List Manager---")
    print("1.Add a new task")
    print("2.View all tasks")
    print("3.Mark a task as complete")
    print("4.Exit")
    print("-"*10)

    # Get user input for the menu choice
    choice=input("Enter your choice (1-4): ")

    # Conditional Statements-to handle the choice
    if choice=='1':
        #Add a new task
        task_description=input("Enter the task description: ").strip()
        if task_description: #Check for non-empty input
            # Store task as a list: [description, status]
            tasks.append([task_description, "Pending"])
            #Storage in tasks list: ["travelling", "Pending"]
            print(f"Task '{task_description}' added.")
        else:
            print("Task description cannot be empty.")

    elif choice=='2':
        # --- View all tasks ---
        if not tasks:
            print("Your To-Do List is empty!")
        else:
            print("\n--- Your Tasks ---")
            # Iteration (for loop) to display tasks
            for index in range(len(tasks)):
                task=tasks[index]
                description,status=task
                if status=="Complete":
                    print(f"{index + 1}. [DONE] {description}")
                    #The [DONE] acts as the visual indicator for "Complete".
                else:
                    print(f"{index + 1}. [ ] {description}")
                    #The [ ] acts as the visual indicator for "Pending".
                    #gives o/p as [ ] travelling
            print("-"*10)

    elif choice=='3':
        # --- Mark a task as complete ---
        if not tasks:
            print("No tasks to mark complete.")
            # Use 'continue' to skip the rest of the loop and show the menu again
            continue

        print("\n Tasks to Complete ")
        # Iteration (for loop) to display tasks for selection
        for index in range(len(tasks)):
            task=tasks[index]
            #["travelling", "Pending"]->indexes are[0:1]
            print(f"{index + 1}. [{task[1]}] {task[0]}")#prints as->1.[ ] travelling
            #If the status is "Pending", o/p will be as to represent an unchecked checkbox.
            #TaskIndex:-index->[0].TaskNumber:-index+1->[1]
            #Task Status:-task[1]->"Pending".TaskDescription:-task[0]->"travelling"
        # Get the task number input
        task_num_str=input("Enter the 'number' of the task to mark complete: ")
        #If the status was "Complete", the output would be 1. [DONE] travelling.
        #We must assume the input is a valid number,bcz user can give the i/p in str formate("hello")
        #if user gave i/p in str formate, for throwing an error we use "int" function.
        task_index=int(task_num_str)-1 #Convert to 0-based index,bcz of index starts from 0

        #Conditional Check for valid index
        if 0<=task_index<len(tasks):
            #Conditional Check for task status
            #[travelling:pending] like as [0:1] in indexing
            #[eating:pending]like as [1:1] in indexing
            if tasks[task_index][1]=="Pending":
                tasks[task_index][1]="Complete"
                print(f"Task '{tasks[task_index][0]}' marked as complete!")
            else:
                print("Task is already complete.")
        else:
            print("Invalid task number.")

    elif choice=='4':
        #Exit the application
        print("Thank you for using the To-Do List Manager. Goodbye!")
        break # Exit the while loop

    else:
        #Invalid Choice
        print("Invalid choice. Please enter a number between 1 and 4.")

#Application completed