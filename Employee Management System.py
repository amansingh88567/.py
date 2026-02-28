#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Employee Dictionary 


# In[2]:


employees={
    101:{"name":"Satya","age":27,"department":"HR","salary":50000},
    102:{"name":"Aman","age":25,"department":"IT","salary":60000}
}


# In[3]:


def add_employee():
    emp_id=int(input("Enter Employee ID:"))
    if emp_id in employees:
        print("Employee ID already exist. Try again,")
        return
    name=input("Enter Name:")
    age=int(input("Enter Age:"))
    department=input("Enter Department:")
    salary=float(input("Enter Salary:"))

    employees[emp_id]={
    "name":name,
    "age":age,
    "department":department,
    "salary":salary,
    }
    print("Employee added successfully!")


# In[4]:


def view_employees():
    if not employees:
        print("No employees available.")
    else:
        print("\nID\tName\tAge\tDepartment\tSalary")
        print("-"*50)
        for emp_id,details in employees.items():
            print(f"{emp_id}\t{details['name']}\t{details['age']}\t{details['department']}\t{details['salary']}")


# In[5]:


print(employees)


# In[6]:


def search_employee():
    emp_id=int(input("Enter Employee ID to search:"))
    if emp_id in employees:
        details=employees[emp_id]
        print("\nEmployee Found:")
        print("Name:",details["name"])
        print("Age:",details["age"])
        print("Department:",details["department"])
        print("Salary:",details["salary"])
    else:
        print("Employee not found,")


# In[7]:


def main_menu():
   while True:
       print("\n=====Employee Management System=====")
       print("1.Add Employee")
       print("2.View All Employees")
       print("3.Search Employee")
       print("4.Exit")

       choice=input("Enter your choice:")
       if choice=="1":
           add_employee()
       elif choice=="2":
           view_employees()
       elif choice=="3":
           search_employee()
       elif choice=="4":
           print("Thank you for using EMS.")
           break
       else:
           print("Invalid choice.please try again.")




# In[ ]:


main_menu()


# 
