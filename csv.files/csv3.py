import csv
emp={"empid":'128',"empname": 'Kamran',"gender":'Male',"city":'Malegaon',"role":'Software Developement',"basic_pay":'35000'}
with open("Emp.csv","w",newline="") as outfiles:
    filed=["empid","empname","basic","gender","city","role","basic_pay"]
    csvWriter=csv.DictWriter(outfiles,fieldnames=filed)
    csvWriter.writeheader()
    csvWriter.writerow(emp)
    outfiles.close()

