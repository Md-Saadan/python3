import os
import csv
print(os.getcwd)
'''
with open("Employee.csv","r") as file:
    csvReader=csv.reader(file)
    next(csvReader)
    total_amount=0
    for l in csvReader:
        print(l)
        total_amount+=int(l[-1])
    file.close()
print("total Bill Amount=",total_amount)
'''

with open ("employee.txt","w",newline="") as outfile:
    csvwriter=csv.writer(outfile)
    csvwriter.writerow(["empid","empname","basic"])
    csvwriter.writerow(["101","Saad","50000"])

    for i in range(2):
        empid=int(input("Enter Employee id"))
        empname=input("Enter Employee Name")
        basic=float(input("Enter Your Basic Salary"))

        csvwriter.writerow([empid,empname,basic])
    outfile.close()

        
