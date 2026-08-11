import tkinter as tk
from tkinter import messagebox
from admin import admin_login
from customer import customer_page
# Later these files connect pannuvom
# from admin import admin_login
# from customer import customer_page
root = tk.Tk()
root.title("Online Shopping System")
root.geometry("800x800")
root.resizable(False, False)
# Background
root.configure(bg="#F4F6F7")

# Title
title = tk.Label(root,text="🛒 ONLINE SHOPPING SYSTEM",font=("Arial", 24, "bold"),bg="#F4F6F7",fg="#2C3E50")
title.pack(pady=40)
# Subtitle
subtitle = tk.Label(root,text="Welcome",font=("Arial",16),bg="#F4F6F7",fg="#555555")
sub = tk.Label(root,text="Are you customer or Admin?",font=("Arial",16),bg="#F4F6F7",fg="#555555")
subtitle.pack()
sub.pack()
# Admin Button Function
def admin_open():
    admin_login()

# Customer Button Function
def customer_open():
    customer_page()

# Admin Button
admin_btn = tk.Button(root,text="🔐 ADMIN LOGIN",font=("Arial",14,"bold"),width=20,height=2,bg="#3498DB",fg="white",command=admin_open)
admin_btn.pack(pady=20)

# Customer Button
customer_btn = tk.Button(root,text="👤CUSTOMER",font=("Arial",14,"bold"),width=20,height=2,bg="#2ECC71",fg="white",command=customer_open)
customer_btn.pack()



# Footer
footer = tk.Label(root,text="Thank you for shopping with us",font=("Arial",10),bg="#F4F6F7",fg="gray")
footer.pack(side="bottom", pady=20)

root.mainloop()
