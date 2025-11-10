


flag=1
book2={}
while flag==1:
    try:
        print("\nEnter Option")
        print("-------------")
        inp=input("\n1.Add Contact\n2.Select Contact by Name\n3.Delete Contact by Name\n4.EXIT\n-->")
        if inp=="1":
            name=input("\nEnter Name: ")
            num=int(input("\nEnter Number: "))
            if name in book2:
                print("\nIt's a existing Name!\n")
            else:
                book2[name]={"Name":name,"Number":num}
                print("\nContact Added Succesfully\n")
        elif inp=="2":
            print("\nSelect Name\n")
            for i in book2.keys():
                print(i)
            data=input("Enter Name: \n")
            if data in book2:
                print(book2[data])
            else:
                print("\nWrong Name.!!!!")
        elif inp=="3":
            print("\nSelect Name\n ")
            for i in book2.keys():
                print(i)
            info=input("Enter Name you want to delete\n-->: ")
            if info in book2:
                rem=book2.pop(info)
                print(rem,"Successfully Removed")
            else:
                print("Wrong Selection")

        elif inp=="4":
            flag=0
        else:
            print("\n Wrong Selection.!!!")
    except:
        print("\nSomthing Wrong!!! Please Try Again")
        