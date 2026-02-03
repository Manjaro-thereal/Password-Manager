
from logging import root
from tkinter import *
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import mysql.connector as sql
from mysql.connector import Error

from appscreen import MainScreen
#create User function
class CreateUser:

    def __init__(self, root):
        self.root = root

        root.geometry("600x550")
        root.title("Create User")
        root.resizable(width=False, height=False)
        mainFrame = Frame(root, width = 600, height = 550, bg = "#621efd")
        mainFrame.pack()
        self.heading = Label(mainFrame, text="Create User", font=("Segoe UI Semibold", 30),fg="white", bg = "#621efd")
        self.heading.place(x=150, y=25)
        #label : username,password,Confirm password,email address,Mobole NO,recovery question, recovery answer
        self.username_label = tk.Label(mainFrame, text="Username*:", font=("Segoe UI Semibold", 14),fg="white", bg = "#621efd")
        self.username_label.place(x=50 ,y=100)
        self.password_label = tk.Label(mainFrame, text="Password*:", font=("Segoe UI Semibold", 14),fg="white", bg = "#621efd")
        self.password_label.place(x=50 ,y=150)
        self.confirmp_label = tk.Label(mainFrame, text="Confirm password*:", font=("Segoe UI Semibold", 14),fg="white", bg = "#621efd")
        self.confirmp_label.place(x=50 ,y=200)
        self.email_a_label = tk.Label(mainFrame, text="e-mail address*:", font=("Segoe UI Semibold", 14),fg="white", bg = "#621efd")
        self.email_a_label.place(x=50 ,y=250)
        self.recovery_q_label = tk.Label(mainFrame, text="Recovery Question*:", font=("Segoe UI Semibold", 14),fg="white", bg = "#621efd")
        self.recovery_q_label.place(x=50 ,y=300)
        self.recovery_a_label = tk.Label(mainFrame, text="Recovery Answer*:", font=("Segoe UI Semibold", 14),fg="white", bg = "#621efd")
        self.recovery_a_label.place(x=50 ,y=350)
   
        #entry field: username, password, email address,Mobole NO,recovery question, recovery answer
        self.username_entry = tk.Entry(mainFrame,font = ("Segoe UI Semibold", 14))
        self.username_entry.place(x=250 ,y=100)
        self.password_entry = tk.Entry(mainFrame,font = ("Segoe UI Semibold", 14), show="*")
        self.password_entry.place(x=250 ,y=150)
        self.confirmp_entry = tk.Entry(mainFrame,font = ("Segoe UI Semibold", 14), show="*")
        self.confirmp_entry.place(x=250 ,y=200)
        self.email_entry = tk.Entry(mainFrame,font = ("Segoe UI Semibold", 14))
        self.email_entry.place(x=250 ,y=250)
        self.recovery_q_entry = tk.Entry(mainFrame,font = ("Segoe UI Semibold", 14))
        self.recovery_q_entry.place(x=250 ,y=300)
        self.recovery_a_entry = tk.Entry(mainFrame,font = ("Segoe UI Semibold", 14))
        self.recovery_a_entry.place(x=250 ,y=350)

        #buttons: submit; clear written text
        self.signup_button = Button(mainFrame, text="submit", font=("Segoe UI Semibold", 14),fg="green", command = self.submit)
        self.signup_button.place(x=225, y=425)
        self.clear_button = Button(mainFrame, text="clear", font=("Segoe UI Semibold", 14),fg="red", command = self.clear)
        self.clear_button.place(x=325, y=425)
        
    def clear(self):
        self.username_entry.delete(0, END)
        self.password_entry.delete(0, END)
        self.confirmp_entry.delete(0, END)
        self.email_entry.delete(0, END)
        self.mobile_entry.delete(0, END)
        self.recovery_q_entry.delete(0, END)
        self.recovery_a_entry.delete(0, END)

    def close(self):
        root.destroy()
    
    def callApp(self, usern):
        rt = Tk()
        c = MainScreen(rt, usern)
        self.close()

    def submit(self):
        if(len(self.username_entry.get()) < 6 or len(self.password_entry.get())<8 or self.confirmp_entry.get() == "" or self.email_entry.get() == "" or self.recovery_q_entry.get() == "" or self.recovery_a_entry.get() == "" or(self.password_entry.get() != self.confirmp_entry.get())):
            messagebox.showerror("details", "Enter your details")
        else:

            try:
                mydb = sql.connect(
                            host = "localhost",
                            user = "root",
                            password = "Root@01",
                            database = "passworddb")
                print("database connection successful")

                cursor = mydb.cursor()

                #check username if it exits in the database 
                cursor.execute("SELECT username from users WHERE username = %s", (self.username_entry.get(),))
                usernames = cursor.fetchone()
                if(usernames != None):
                    messagebox.showerror("create User", "username exists")
                else:
                    cursor.execute("INSERT INTO users(username, password, email, recovery_question, recovery_answer) VALUES(%s, %s, %s, %s, %s)", (self.username_entry.get(), self.password_entry.get(), self.email_entry.get(), self.recovery_q_entry.get(), self.recovery_a_entry.get()))
                    mydb.commit()
                    print("User created")
                    #save primary key
                    login_username = self.username_entry.get()
                    #start main app
                    #call appscreen(root,login_username)
                    self.callApp(login_username)


            except Error as err:
                print(f"Error: {err}")

"""
root = Tk()
cs = CreateUser(root)
root.mainloop()
"""