import os
from datetime import datetime

from colorama import Fore, Style, init

init(autoreset=True)

#OOP
class Task:
    def __init__(self, description, priority="3", done=False, timestamp=None):
        self.description = description
        self.priority = priority
        self.done = done

        self.timestamp = (
            timestamp if timestamp else datetime.now().strftime("%Y-%m-%d %H:%M")
        )  # Get defauld time

    def to_string(self):
        return f"{self.description}, {self.done}"


class TodoApp:
    def __init__(self):
        self.tasks = []
        self.load_tasks()

    #Load task wen reopen
    def load_tasks(self):
        try:
            if os.path.exists("tasks.txt"):
                with open("tasks.txt", "r") as f:
                    for line in f:
                        parts = line.strip().split(",")
                        if len(parts) == 4:
                            desc = parts[0].strip()
                            prio = parts[1].strip()
                            done = parts[2].strip() == "True"
                            tmstmp = parts[3].strip()

                            new_task = Task(desc, prio, done, tmstmp)
                            self.tasks.append(new_task)
        except Exception as e:
            print(f"{Fore.RED}Error loading tasks: {e}")

    #Add Tasks
    def add_task(self):
        description = input("Enter Your Task: ")
        if description.strip():
            print(f"{Fore.YELLOW}Select Priority: 1 (High), 2 (Medium), 3 (Low)")
            priority = input("Priority: ")

            if priority not in ["1", "2", "3"]:
                print(f"{Fore.RED}Invalid Priority! Task Added as 'Low'")

            self.tasks.append(Task(description, priority))
            print(f"{Fore.GREEN}Task Added with Priority {priority}! ✅")
        else:
            print(f"{Fore.RED}Task cannot be empty!")

    #Display Tasks
    def display_tasks(self):
        print(f"\n{Fore.MAGENTA}{Style.BRIGHT}--- YOUR TO-DO LIST ---")
        if not self.tasks:
            print(f"{Fore.WHITE}Your list is empty! 💨")
        else:
            for i, task in enumerate(self.tasks, start=1):
                p_color = Fore.WHITE
                p_text = "Low"

                if task.priority == "1":
                    p_color = Fore.RED  # High
                    p_text = "HIGH"
                elif task.priority == "2":
                    p_color = Fore.YELLOW  # Medium
                    p_text = "MEDIUM"
                else:
                    p_color = Fore.CYAN  # Low
                    p_text = "LOW"

                status = f"{Fore.GREEN}✅" if task.done else f"{Fore.RED}❌"

                print(
                    f"{Fore.WHITE}{i}. {status} {p_color}{task.description} - {p_text} {Style.DIM}({task.timestamp})"
                )

    #Mark Done Tasks
    def mark_task_done(self):
        self.display_tasks()
        if self.tasks:
            try:
                task_no = int(input(f"{Fore.WHITE}Enter task number to mark as done: "))
                index = task_no - 1
                if 0 <= index < len(self.tasks):
                    self.tasks[index].done = True
                    print(f"{Fore.GREEN}Marked as done! 🎉")
                else:
                    print(f"{Fore.RED}Invalid task number!")
            except ValueError:
                print(f"{Fore.RED}Please enter a valid number!")

    #Delete Tasks
    def delete_task(self):
        self.display_tasks()
        if self.tasks:
            try:
                task_no = int(input("Enter task number to delete: "))
                index = task_no - 1
                if 0 <= index < len(self.tasks):
                    removed = self.tasks.pop(index)
                    print(f"{Fore.GREEN}Removed: {removed.description}")
                else:
                    print(f"{Fore.RED}Invalid task number!")
            except ValueError:
                print(f"{Fore.RED}Please enter a valid number!")

    #Save Tasks
    def save_tasks(self):
        with open("tasks.txt", "w") as f:
            for task in self.tasks:
                f.write(
                    f"{task.description},{task.priority},{task.done}, {task.timestamp}\n"
                )
        print(f"{Fore.GREEN}All tasks saved! 💾")

    #Menu 
    def display_menu(self):
        print(f"\n{Fore.CYAN}{Style.BRIGHT}--- 🚀 SUPER TO-DO APP ---")
        print(f"{Fore.YELLOW}1. Add Task")
        print(f"{Fore.YELLOW}2. View Tasks")
        print(f"{Fore.YELLOW}3. Delete Tasks")
        print(f"{Fore.YELLOW}4. Mark as Done")
        print(f"{Fore.RED}5. Exit")

#Choices
def main():
    my_app = TodoApp()
    while True:
        my_app.display_menu()
        choice = input("Select an option: ")
        if choice == "1":
            my_app.add_task()
        elif choice == "2":
            my_app.display_tasks()
        elif choice == "3":
            my_app.delete_task()
        elif choice == "4":
            my_app.mark_task_done()
        elif choice == "5":
            my_app.save_tasks()
            print(f"{Fore.CYAN}Exiting... Have a nice day! 👋")
            break
        else:
            print(f"{Fore.RED}Invalid choice, try again!")


if __name__ == "__main__":
    main()
