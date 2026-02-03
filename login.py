from tkinter import *
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import mysql.connector as sql
from mysql.connector import Error

from createUser import CreateUser
from appscreen import MainScreen
class LoginScreen:

    def __init__(self, root):

        #First Screen: login screen
        self.root = root
        root.geometry("600x500")
        root.title("Login")
        root.resizable(width=False, height=False)
        mainFrame = Frame(root, width = 600, height = 500, bg = "#621efd")
        mainFrame.pack()
        self.heading = Label(mainFrame, text="Login", font = ("Segoe UI Semibold", 30),fg="white", bg = "#621efd")
        self.heading.place(x = 250, y = 100)
        
        #logins label
        self.username_label = Label(root, text="Username: ", font = ("Segoe UI Semibold", 14),fg="white", bg = "#621efd")
        self.username_label.place(x= 100, y= 180)
        self.password_label = Label(root, text="Password: ", font = ("Segoe UI Semibold", 14),fg="white", bg = "#621efd")
        self.password_label.place(x = 100, y= 245)
        #logins entry
        self.username_entry = Entry(root, font = ("Segoe UI Semibold", 14))
        self.username_entry.place(x = 200, y= 185)
        self.password_entry = Entry(root, font = ("Segoe UI Semibold", 14), show = "*")
        self.password_entry.place(x= 200,y= 250)

        self.submit_button = Button(root, text="login", font = ("Segoe UI Semibold", 14),fg="green",  width = 10,command = self.login)
        self.submit_button.place(x= 120, y=355)
        self.signup_button = Button(root, text="Create User", font = ("Segoe UI Semibold", 14),fg="blue", command = self.callCreate)
        self.signup_button.place(x= 334, y=355)

        #self.resetLogin_button= Button(root, text="Forgot login", font = ("Segoe UI Semibold", 14),fg="red")
        #self.resetLogin_button.place(x= 200, y=355)

    def callCreate(self):
        rt = Tk()
        cs = CreateUser(rt)
        self.close()
    def callApp(self, usern):
        rt = Tk()
        c = MainScreen(rt, usern)
        self.close()
    def close(self):
        self.root.destroy()
    def login(self):
        if(self.username_entry.get() == "" or self.password_entry.get() == ""):
            messagebox.showerror("login", "Enter Your Valid Credentials")
    
        else:
            mydb = None
            try:
                mydb = sql.connect(
                            host = "localhost",
                            user = "root",
                            password = "Root@01",
                            database = "passworddb")

                print("database connection successful")
                cursor = mydb.cursor()

                #query: retrive logins in database
                cursor.execute("SELECT username, password FROM users WHERE username = %s and password = %s",(self.username_entry.get(), self.password_entry.get()))
                results = cursor.fetchone() #logins
                print(results)
                if(results == None):
                    messagebox.showerror("login error", "Login not found")
                else:
                    print("log in successful")
                    #save primary key
                    login_username = self.username_entry.get()
                    #call appscreen(root, login_username)
                    self.callApp(login_username)

            except Error as err:
                print(f"Error: {err}")
root = Tk()   
ls = LoginScreen(root)
root.mainloop()
