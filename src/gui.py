import utils
import FreeSimpleGUI as sg


label = sg.Text("Type in to-do")
input_text = sg.Input(tooltip="Enter to do", key="todo")
add_button = sg.Button("Add")


window = sg.Window("To-do App", 
                   layout=[[label, input_text, add_button]],
                   font=('Helvetica', 20))


while True:
    event, values = window.read()
    #print(f"invoked {event} event and the corresponding value is {values}")
    match event:
        case "Add":
            content = utils.get_todos()
            add_todo = values['todo'] + "\n"
            content.append(add_todo)
            utils.write_todos(content)
        case sg.WIN_CLOSED:
            break

window.close()