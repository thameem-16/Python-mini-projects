Tasks=[]

while True:
    print("1. Add a Task")
    print("2. List the Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice=int(input('Enter your choice: '))

    if choice == 1:
        task=input('Enter your task: ')
        Tasks.append(task)
    elif choice == 2:
        for i, task in enumerate(Tasks):
            print(f'{i+1}. {task}')
    elif choice == 3:
        task=input('Enter the task: ')
        if task in Tasks:
            Tasks.remove(task)
    elif choice == 4:
        break
    else:
        print('Invalid choice')