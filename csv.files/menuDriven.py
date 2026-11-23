'''
Write a menu Driven Application by using python to perform following operatons by using functions as follows
1: to create a file with name "xyz.csv"
2: to display all data from the csv file
3: to backup
4: to delete the backup file
5: to check if a record is present in the file or not
6: to exit form the Application

    '''
print('''1: to create a file with name "xyz.csv"
2: to display all data from the csv file
3: to backup
4: to delete the backup file
5: to check if a record is present in the file or not
6: to exit form the Application
''')

import os
import csv
headers=["sid","sname","city","gender","total"]

def createFile(file_name):
    if os.path.exists(file_name):
        print("File is Already Present")
    else:
        with open(file_name,"w") as file:
            csvWriter=csv.DictWriter(file,fieldnames=headers)
            print("File is created!")
            file.colse()

def display_records(file_name):
    with open("Employee.csv","r") as infile:
            csvReader=csv.DictReader(infile)
            records=list(csvReader)
    
            if len(records)==0:
                print("No Records")
            else:
                return records

def backupfile(file_name):
    pass 

def delfile(file_name):
    os.remove(file_name)
    print("Backup file is deleted successfully!")

def check_record(file_name):
    pass 

def exit():
    print("Menu Driven Application closed")

o=int(input("Type an option: "))
if o==1:
    createFile(input("Enter the file name: "))
elif o==2:
    display_records(input("Enter File Name:"))
elif o==3:
    backupfile(input("Enter File Name"))
elif o==4:
    delfile(input("Enter File Name"))
elif o==5:
    check_record()
elif o==6:
    exit()
    print("Menu Application Is Closed!")
else:
    print("Invalid Number")
