print(".............CALCULATOR...............")
f_num = int(input("PLZ ENTER FIRST NUMBER :"))
s_num = int(input("OLZ ENTER SECOND NUMBER :"))
option = input("CHOSE YOUR OPTION(add,sub,zarab,taqseem) :").lower()
if option == "add":
    print("RESULT", f_num + s_num)
elif option == "sub":
    print("RESULT", f_num - s_num)
elif option == "zarab":
    print("RESULT", f_num * s_num)
else:
    print("RESULT ", f_num / s_num)
