import utils
import FreeSimpleGUI as sg


label = sg.Text("Type in to-do")
input_text = sg.Input(tooltip="Enter to do", key="todo")
add_button = sg.Button("Add")
todo_list = sg.Listbox(values=utils.get_todos(), size=(40,10), enable_events=True, key="todos")
edit_button = sg.Button("Edit")
complete_button = sg.Button("Complete")


window = sg.Window("To-do App", 
                   layout=[[label], [input_text, add_button], [todo_list, edit_button, complete_button]],
                   font=('Helvetica', 20))


while True:
    event, values = window.read()
    print(event)
    print(values)
    match event:
        case "Add":
            content = utils.get_todos()
            add_todo = values['todo'] + "\n"
            content.append(add_todo)
            utils.write_todos(content)
            window["todos"].update(values = content)
        case "Edit":
            try:
                edit_todo = values["todos"][0]
                new_todo = values["todo"]
                content = utils.get_todos()
                index = content.index(edit_todo)
                content[index] = new_todo
                utils.write_todos(content)
                window["todos"].update(values = content)
            except IndexError:
                sg.popup("Please select todo item to edit")
        case "todos":
            window["todo"].update(value = values["todos"][0])
        case "Complete":
            try:
                content = utils.get_todos()
                content.remove(values['todo'])
                utils.write_todos(content)
                window["todos"].update(values = content)
                window["todo"].update(value = "")
            except IndexError:
                sg.popup("Please select todo item to complete")
            except Exception:
                sg.popup("Please select todo item to complete")
        case sg.WIN_CLOSED:
            break

window.close()