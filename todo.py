def get_tasks():
    return ["Einkaufen gehen", "Code Review machen", "Erstes PR erstellen"]


def print_tasks(tasks):
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")


if __name__ == "__main__":
    print_tasks(get_tasks())
