#Module 1: RBAC and Authentication Mini-App

#Simple Authentication and Access Control
#This shows "Confidentiality" from the CIA Triad

#Hardcoded users and their roles

users = {
    "admin": "admin",   # admin role
    "user": "user"      # normal user role
}

#login function
def login():
    name = input("Enter your username (admin/user): ")  
    if name in users:                     
        print("Login successful:", name)
        return users[name]                
    else:
        print("Login failed")#if username not found
        return None

#admin-only function
def admin_task():
    print("Only admin") #only admin can do this

# User-only function
def user_task():
    print("Only user")  


role = login()#call login and get role

#Checking role and give access
if role == "admin":
    admin_task()
elif role == "user":
    user_task()
else:
    print("Access denied")

#Explain CIA 
print("\nThis shows confidentiality,only authorized roles can access certain information.")
