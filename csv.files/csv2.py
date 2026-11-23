import csv

'''with open("Emp.csv","r") as f1:
    csvReader=csv.reader(f1)
    for row in csvReader:
        print(row)
        total+=int(row["basic_pay"])
        f1.close()
        print(f"Total Salary:{total}")'''

with open("Emp.csv","r") as outfilse:
    csvReader=csv.DictReader(outfilse)
    total=0
    for r in csvReader:
        if r["City"]==["Mumbai"]:
            # print(r["basic_pay"])
            r["basic_pay"]=str(int(r["basic_pay"])+0.1*int(r["basic_pay"]))
        print(r)







    