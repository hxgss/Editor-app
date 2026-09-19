from tkinter import *
from tkinter import filedialog, messagebox

class EditorApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Editor App")
        self.master.geometry("640x480")

        self.menubar = Menu(master)
        self.master.config(menu=self.menubar)

        # File Menu
        self.filemenu = Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="File", menu=self.filemenu)
        self.filemenu.add_command(label="New", command=self.new_save_file)
        self.filemenu.add_command(label="Open", command=self.open_file)
        self.filemenu.add_command(label="Save", command=self.save_to_file)
        self.filemenu.add_command(label="Save as...", command=self.save_file)
        self.filemenu.add_command(label="Close", command=self.close_file)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Quit", command=self.quit_app)

        # Edit Menu
        self.editmenu = Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Edit", menu=self.editmenu)
        self.editmenu.add_command(label="Undo", command=self.undo)
        self.editmenu.add_command(label="Redo", command=self.redo)
        self.editmenu.add_separator()
        self.editmenu.add_command(label="Cut", command=self.cut)
        self.editmenu.add_command(label="Copy", command=self.copy)
        self.editmenu.add_command(label="Paste", command=self.paste)

        # Help Menu
        self.helpmenu = Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Help", menu=self.helpmenu)
        self.helpmenu.add_command(label="About", command=self.about_popup)
        self.helpmenu.add_command(label="Check for updates...", command=self.updates_check)
        self.helpmenu.add_command(label="Submit a bug report...", command=self.bug_report)

        self.filename = StringVar()
        self.file_name = Entry(master, state='readonly', textvariable=self.filename, relief=FLAT)
        self.file_name.pack(fill=X)

        self.text_area = Text(master, undo=True)
        self.text_area.pack(expand=YES, fill=BOTH)

    # File Menu Commands
    def new_save_file(self):
        self.filename.set('')
        self.text_area.delete(1.0, END)
        self.save_file()

    def open_file(self):
        try:
            self.text_area.delete(1.0, END)
            self.file_path = filedialog.askopenfilename()
            self.get_file_name = self.file_path if self.file_path else ''
            if self.file_path:
                with open(self.file_path, 'r') as f:
                    content = f.read()
                self.text_area.insert(1.0, content)
                self.filename.set(self.get_file_name)
        except:
            messagebox.showerror("Error", "Could not open file")

    def save_file(self):
        filedialog.asksaveasfilename()

    def save_to_file(self):
        with open(self.filename.get(), 'w') as f:
            f.write(self.text_area.get(1.0, END))
        self.filename.set(self.filename.get())

    def close_file(self):
        self.save_to_file()
        self.text_area.delete(1.0, END)
        self.filename.set('')

    def quit_app(self):
        self.master.quit()

    # Edit Menu Commands
    def undo(self):
        try:
            self.text_area.edit_undo()
        except TclError:
            pass

    def redo(self):
        try:
            self.text_area.edit_redo()
        except TclError:
            pass
    
    def cut(self):
        self.text_area.event_generate("<<Cut>>")
    
    def copy(self):
        self.text_area.event_generate("<<Copy>>")

    def paste(self):
        self.text_area.event_generate("<<Paste>>")

    # Help Menu Commands
    def about_popup(self):
        messagebox.showinfo("About", f"This editor is a test app for the implementation of the menu bar.")

    def updates_check(self):
        messagebox.showinfo("Updates", f"This editor is up to date.")

    def bug_report(self):
        self.bugwin = Toplevel(self.master)
        self.bugwin.title("Bug Report")
        self.label = Label(self.bugwin, text='Describe the bug')
        self.label.pack()
        self.entry = Entry(self.bugwin, textvariable=self.filename)
        self.entry.pack()
        self.button = Button(self.bugwin, text='Send report', command=self.bugwin.destroy)
        self.button.pack()

if __name__ == "__main__":
    root = Tk()
    app = EditorApp(root)
    root.mainloop()
