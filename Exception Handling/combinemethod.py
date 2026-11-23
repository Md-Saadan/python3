# import os
# os.chdir("D:\\")
# with open("Salary.txt","r+") as f2:
#     print(f2.read())
#     f2.seek(0)
#     f2.truncate()
#     f2.write("Hello")
#     f2.seek(0)
#     print(f2.read())
#     f2.close()


with open("Product Details.txt","r+") as f1:
    print(f1.read())
    # f1.seek()
    f1.write("1 product Name---CPU,2 Qty---5,3 Amount---15000\n")
    f1.seek(0)
    print(f1.read())
    f1.write("1 product Name---Mouse ,2 Qty---10 ,3 Amount---450\n")
    f1.seek(0)
    print(f1.read())
    f1.write("1 product Name---Keyboard,2 Qty---15,3 Amount---15000\n")
    f1.seek(0)
    print(f1.read())
    f1.close()
