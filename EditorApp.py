import webbrowser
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
        self.text_area.edit_reset()

    def open_file(self):
        file_path = filedialog.askopenfilename()

        if not file_path:
            return

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except OSError:
            messagebox.showerror("Error", "Could not open file")
            return

        self.text_area.delete(1.0, END)
        self.text_area.insert(1.0, content)
        self.text_area.edit_reset()
        self.filename.set(file_path)

    def save_file(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        )

        if not path:
            return

        self.filename.set(path)
        self.save_to_file()

    def save_to_file(self):
        if not self.filename.get():
            self.save_file()
            return

        try:
            with open(self.filename.get(), 'w', encoding='utf-8') as f:
                f.write(self.text_area.get(1.0, END))
        except OSError:
            messagebox.showerror("Error", "Could not save file")

    def close_file(self):
        if self.filename.get():
            self.save_to_file()

        self.text_area.delete(1.0, END)
        self.text_area.edit_reset()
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
        messagebox.showinfo("About", "A simple text editor built with Python and Tkinter.")

    def updates_check(self):
        messagebox.showinfo("Updates", "No update check is built into this app.")

    def bug_report(self):
        self.bugwin = Toplevel(self.master)
        self.bugwin.title("Bug Report")

        self.label = Label(self.bugwin, text='Describe the bug')
        self.label.pack()

        self.bug_text = StringVar()
        self.entry = Entry(self.bugwin, textvariable=self.bug_text)
        self.entry.pack()

        self.button = Button(
            self.bugwin,
            text='Open GitHub Issues',
            command=self.open_bug_report,
        )
        self.button.pack()

    def open_bug_report(self):
        webbrowser.open("https://github.com/hxgss/Editor-app/issues/new")
        self.bugwin.destroy()


if __name__ == "__main__":
    root = Tk()
    app = EditorApp(root)
    root.mainloop()
