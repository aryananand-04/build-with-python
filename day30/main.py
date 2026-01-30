# Password Manager Improved

import tkinter as tk
import tkinter.messagebox as mb
import random
import json

FONT = ("Arial", 12)
BTN_FONT = ("Arial", 10)
DEFAULT_USERNAME = "myemail@mydomain.zyx"
DEFAULT_PASS_LENGTH = 12
LETTERS = "AaBbCcDdEeFfGgHhIiJjKkLlMmNnOoPpQqRrSsTtUuVvWwXxYyZz"
NUMBERS = "1234567890"
SYMBOLS = "!@#$%^&*()-_=+[{}]<>"
DATA_FILE = "data.json"


def generate_password():
    """Generates a password matching the parameters and copies it to the clipboard."""
    l_list = [let for let in LETTERS]
    n_list = [num for num in NUMBERS]
    s_list = [sym for sym in SYMBOLS]
    password = ""
    for _ in range(DEFAULT_PASS_LENGTH):
        n = random.randint(1, 10)
        if n <= 6:
            password += random.choice(l_list)
        elif n <= 9:
            password += random.choice(n_list)
        else:
            password += random.choice(s_list)

    password_fld.delete(0, tk.END)
    password_fld.insert(0, password)
    bottom_frame.clipboard_clear()
    bottom_frame.clipboard_append(password)


def add_entry():
    """Checks the validity of the provided values and saves them into the file."""
    new_entry = [
        website_fld.get(),
        email_fld.get(),
        password_fld.get()
    ]
    entries_valid = True
    for field in new_entry:
        if field == "":
            entries_valid = False
            break
    if not entries_valid:
        mb.showwarning(title="Warning", message="Please fill out all fields.")
    else:
        confirm = mb.askokcancel(title=new_entry[0], message="Please confirm the following are correct:\n\n"
                                                             f"Email/Username: {new_entry[1]}\n"
                                                             f"Password: {new_entry[2]}\n\n"
                                                             f"Save entry?")
        if confirm:
            write_data(new_entry)
            website_fld.delete(0, tk.END)
            password_fld.delete(0, tk.END)


def write_data(entry_list):
    """Takes a LIST and writes the contents into the file in JSON format."""
    entry_dict = {
        entry_list[0]: {
            "email": entry_list[1],
            "password": entry_list[2]
        }
    }

    data = load_data()
    if data is not None:
        data.update(entry_dict)
    else:
        data = entry_dict

    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def load_data():
    """Loads the data file, returns a DICT or None."""
    try:
        with open(DATA_FILE, "r") as f:
            try:
                data = json.load(f)
                return data
            except json.JSONDecodeError:
                return None
    except FileNotFoundError:
        return None


def search():
    """Searches the data for an entry matching the string in the "Website" field."""
    search_text = website_fld.get()
    if search_text != "":
        result = search_data(search_text)
        if result is not None:
            mb.showinfo(title=search_text, message=f"Entry found:\n\n"
                                                   f"Email/Username: {result['email']}\n"
                                                   f"Password: {result['password']}")
        else:
            mb.showwarning(title=search_text, message=f"No matching entry was found.")


def search_data(name):
    """Takes a STR and searches for it in the data, returns a DICT or None if not found."""
    data = load_data()
    if data is not None:
        try:
            found = data.get(name)
            return found
        except KeyError:
            return None
    else:
        return None


root = tk.Tk()
root.title("Password Manager Improved")
root.iconbitmap("icon.ico")
root.geometry("500x400")
root.resizable(False, False)

top_frame = tk.Frame(root)
top_frame.pack()
canvas = tk.Canvas(top_frame, width=200, height=200, highlightthickness=0)
logo_img = tk.PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.pack(padx=20, pady=20)

bottom_frame = tk.Frame(root)
bottom_frame.pack()
website_lbl = tk.Label(bottom_frame, text="Website:", font=FONT, width=16)
website_lbl.grid(row=0, column=0, pady=4)
email_lbl = tk.Label(bottom_frame, text="Email/Username:", font=FONT, width=16)
email_lbl.grid(row=1, column=0, pady=4)
password_lbl = tk.Label(bottom_frame, text="Password:", font=FONT, width=16)
password_lbl.grid(row=2, column=0, pady=4)

email_fld = tk.Entry(bottom_frame, font=FONT, width=32)
email_fld.grid(row=1, column=1, columnspan=2, pady=4)
email_fld.insert(0, DEFAULT_USERNAME)
add_btn = tk.Button(bottom_frame, text="Add", font=BTN_FONT, bg="#ddd", width=32, relief="raised",
                    command=add_entry)
add_btn.grid(row=3, column=1, columnspan=2, pady=8)

website_fld = tk.Entry(bottom_frame, font=FONT, width=16)
website_fld.grid(row=0, column=1, padx=8, pady=4)
website_fld.focus()
password_fld = tk.Entry(bottom_frame, font=FONT, width=16)
password_fld.grid(row=2, column=1, padx=8, pady=4)

search_btn = tk.Button(bottom_frame, text="Search", font=BTN_FONT, width=15, relief="raised", command=search)
search_btn.grid(row=0, column=2, padx=7, pady=4)
password_btn = tk.Button(bottom_frame, text="Generate Password", font=BTN_FONT, width=15, relief="raised",
                         command=generate_password)
password_btn.grid(row=2, column=2, padx=7, pady=4)

root.mainloop()
