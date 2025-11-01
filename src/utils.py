FILE_PATH = "todos.txt"


def get_todos(file_path = FILE_PATH):
    """ This function is used to read the file content(todos) from FILE_PATH i.e, todos.txt"""
    with open(file_path, "r") as file:
        content = file.readlines()
    return content


def write_todos(todos, file_path = FILE_PATH):
    """used to add todo items into a file"""
    with open(file_path, "w") as file:
        file.writelines(todos)



if __name__ == "__main__":
    todo_item = ["Wash dishes\n", "Do laundry\n"]
    write_todos(todo_item)    
    content = get_todos()
    print(content)
    
    
