#tkinter module and library

import tkinter as tk

#filedialog - dialogue khonsa file - save open / message box - pop up 
from tkinter import filedialog, messagebox

# Main Window code 
root= tk.Tk()
root.title("Simple Text Editor")
root.geometry("800x600")

# create text area 
text= tk.Text(
    root,
    wrap=tk.WORD,
    font=("helvetica", 12)
)
    
text.pack(expand=True,fill=tk.BOTH) # to fill full page of root


# Main Logic

# Function to create a new file 
def newfile():
    text.delete(1.0 , tk.END)

# function 2 - to open new file

def openfile():
    #open file dialogue
    file_path= filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text file", "*.txt")]
    )

    if file_path:
        #open selected file
        with open(file_path, "r") as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())  


# function 3 - save the file

def save_file():
    #open save file dialogue
    file_path= filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text file", "*.txt")]
    )

    if file_path:
        # to save everything that has written by "w" in save file 
        with open(file_path, "w") as file:
            file.write(text.get(1.0, tk.End))


    messagebox.showinfo("Info", "File saved successfully")

# create Menu bar

menu = tk.Menu(root) # mai menu juda hua root se 
root.config(menu=menu) # to jude hue with root

file_menu = tk.Menu(menu)

# New , open file , save , exit

#add file menu to menu bar
menu.add_cascade(label="file", menu=file_menu) #create ribbon

# and the option of ribbon 
file_menu.add_command(label="New" , command=newfile)
file_menu.add_command(label="open" , command=openfile)
file_menu.add_command(label="Save" , command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

#start and keeps the window open
root.mainloop()
