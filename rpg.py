import tkinter as tk
root = tk.Tk()

# Window Info
root.title("toz's Delve into the Dungeon")
root.geometry('600x400+50+50')
root.configure(bg = 'black')

#Title
title = tk.Label(root, text = "DELVE INTO THE DUNGEON", fg = 'white', bg = 'black')
title.pack(pady = '10')

#Entry Box
def entrybox_answer():
    answer = entry.get()
    answerdisplay = tk.Label(root, text = f'{answer}')
    answerdisplay.pack(pady = '20')
    return answer

entryframe = tk.Frame(root, bg = 'lightgray')
entryframe.pack(side = tk.BOTTOM, fill = tk.X)

returnbox = tk.Button(entryframe, bg = 'lightgray', text = "Enter", command = entrybox_answer, width = '20')
returnbox.pack(side = tk.LEFT, pady = '5', padx = '10')

entry = tk.Entry(entryframe, bg = 'lightgray')
entry.pack(pady = '200')
entry.insert(0, "Enter your answer here...")
entry.pack(side = tk.BOTTOM, fill = tk.X, pady = '10', padx = '10')

menu = tk.Menu(root)
root.config(menu = menu)

menu.add_command(label = "Quit", command = quit)

#Text

#Don't Touch.
root.mainloop()
