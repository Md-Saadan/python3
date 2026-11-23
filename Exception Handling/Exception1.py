import os
# os.chdir("D:\\")

'''with open("Employee.txt","r") as fr,open("Salary.txt","w") as fw:
    filedata=fr.readlines()
    for line in filedata:
        l=list(line.split())
        print(l)
        fw.write(f"{l[0]}  {l[-1]}\n")
'''

class Fileoperator:
    def __init__(self,sourse,dest):
        self.sourse=sourse
        self.dest=dest

    def copydata(self):
        with open("Empolyee.txt","r") as fr,open ("Salary.txt","w") as fw:
            filedata=fr.readlines()
        for line in filedata:
            l=list(line.split())
            print(l)
            fw.write(f"{l[0]}  {l[-1]}\n")
            fr.close()
            fw.close()


