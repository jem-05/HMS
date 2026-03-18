#welcome
print()
print("***********WELCOME TO KING'S PLACE HOTEL*******************")
print()

                                #GETTING USER'S INFORMATION.

name = input("Please Enter Your Name: ").upper()
address = input("Enter Your Address: ").upper
phoneNumber = input("Enter Your Phone Number: ")

if len(phoneNumber) != 11:
    print("Invalid number, Number is not up to 11 digits")
    phoneNumber = int(input("Enter Your Phone Number: "))
checkInDate = input("Enter check in date: ")
checkInTime = input("Enter check in Time: ")
nights = int(input("Enter number of nights: "))

if nights <1 :
    print("Invalid input")
    nights = int(input("Enter number of nights: "))
nextKin =  input("Next of Kin: ")
nextKinNo =  input("Next of Kin's phone number: ")

if len(nextKinNo) != 11:
    print("Invalid number, Number is not up to 11 digits")
    nextKinNo =  input("Next of Kin's phone number: ")
print("Welcome",name)
print()

                                                    #ROOM SECTION

print("*****************************************AVAILIABLE PACKAGES**********************************************")
print()
print("CHECKOUT OUR AFFORDABLE PACKAGES.")
print()
print("For Single Room  ----#5000 per night, input 1")
print()
print("For Double Room  ----#10000 per night, input 2")
print()
print("For Suite        ----#22000 per night, input 3")
print()
print("For VIP Package  ----#50000 per night, input 4")
print()
print("For VVIP Packaage----#80000 per night, input 5")
print()
desire = input("Enter your choice: ")

if desire == '1':
    roomPrice = 5000 * nights
    print("Sigle room",nights,"nights= ",roomPrice)
elif desire == '2':
    roomPrice = 10000 * nights
    print("Double Rooms",nights,"nights= ",roomPrice)
elif desire == '3':
    roomPrice = 22000 * nights
    print("Suite for",nights,"nights= ",roomPrice)
elif desire == '4':
    roomPrice = 50000 * nights
    print("VIP Room",nights,"nights= ",roomPrice)
elif desire == '5':
    roomPrice = 80000 * nights
    print("VVIP Room",nights,"nights= ",roomPrice)
else:
    print("Not avaliable")
print()
response = input("Would you love to see our other Services ?, Yes or No: ").lower()
if response == "yes":
    pass
elif response == "no":
    print("Total Cost: room:",roomPrice)
    #PAYMENT METHOD
    print()
    pay = input("How would you like to make the payments?, cash or transfer: ").lower()
    print("*********************OPAY**************************")
    if pay == "cash":
        print("Give the cash to the Cashier")
    elif pay == "transfer":
        print("Expected to pay : ",roomPrice)
        print("""
                    Name: GROUP SEVEN
                    Bank Name: Opay
                    Hotel Account Number: 09015400626
                    Please transfer the exact amount for seamless transaction           
              """)
        done = input("Have you made the transaction: ").upper()
        if done == "YES":
            print("Transaction Successful")
        elif done == "NO":
            print("Please Try Again")
            print("""
        Name: GROUP SEVEN
        Bank Name: Opay
        Hotel Account Number: 09015400626
        Please transfer the exact amount for seamless transaction           
                    """)
            done = input("Have you made the transaction: ").lower()
                                                            #RECEIPT

            print("*******************************RECEIPT*************************************")
            print("*******************************KING'S PALACE HOTELS************************")
            print("Name :",name)
            print("***************************************************************************")
            print("Address :", address)
            print("***************************************************************************")
            print("Check in date", checkInDate)
            print("***************************************************************************")
            print("Check in Time :",checkInTime)
            print("***************************************************************************")
            print("Expenses :",roomPrice)
            print("***************************************************************************")
            print("We Look Forward To Seeing You Again.")
            
        else:
            print("Invalid, Transaction failed.")
    else:
            print("Invalid Entry...")
else:
    print("Invalid Entry")
    
print()

                                                #FOOD MENU

print("********************************FOOD MENU*****************************************")
print("THIS IS A LIST OF AVALIABLE DELIGHTS")
print()
print("For Eba and Egusi = #4500 per plate, input 1")
print()
print("For Jellof-Rice and Fried-Rice = #5000 per plate, input 2")
print()
print("For Sharwama = #4500,  input 3")
print()
print("For Pizza = #5000, input 4")
print()
print("For Yam and Egg = #5000 per plate, input 5")
print()
print("For White-Rice = #4500 per plate, input 6")
print()
print("For Pounded Yam and Efo-riro = #7000 per plate, input 7")
print()
print("For Spaghetti and Snail = #3500 per plate, input 8")
print()
food = input("What Do You Care For?: ")
no_plate = int(input("How Many Plates/Packs: "))

if food == '1':
    foodPrice = 4500 * no_plate
    print("Eba and Egusi,",no_plate,"a Plate: ",foodPrice)
elif food == '2':
    foodPrice = 5000 * no_plate
    print("Jellof-Rice and Fried-Rice,",no_plate,"Plates/Packs: ",foodPrice)
elif food == '3':
    foodPrice = 4500 * no_plate
    print("Sharwama,",no_plate,"Plates/Packs: ",foodPrice)
elif food == '4':
    foodPrice = 4500 * no_plate
    print("Pizza,",no_plate,"Plates/Packs: ",foodPrice)
elif food == '5':
    foodPrice = 5000 * no_plate
    print("Yam and Egg,",no_plate,"Plates/Packs: ",foodPrice)
elif food == '6':
    foodPrice = 4500 * no_plate
    print("White-Rice,",no_plate,"Plates/Packs: ",foodPrice)
elif food == '7':
    foodPrice = 7000 * no_plate
    print("Pounded Yam and Efo-riro,",no_plate,"Plates/Packs: ",foodPrice)
elif food == '8':
    foodPrice = 3500 * no_plate
    print("Spaghetti and Snail,",no_plate,"Plates/Packs: ",foodPrice)
else:
    print("Not available")
print()
resp = input("Would you like to continue? Yes or No: ").upper()

if resp == "NO":
    print()
    print("Total Cost: room:",roomPrice,"+ food:",foodPrice,"=",roomPrice + foodPrice)
    #PAYMENT METHOD
    print()
    
    pay = input("How would you like to make the payments?, cash or transfer: ").lower()
    print("*********************OPAY**************************")
    if pay == "cash":
        print("Give the cash to the Cashier")
    elif pay == "transfer":
        print("Expected to pay : ",roomPrice + foodPrice)
        print("""
                Name: GROUP SEVEN
                Bank Name: Opay
                Hotel Account Number: 09015400626
                Please transfer the exact amount for seamless transaction           
              """)
        done = input("Have you made the transaction: ").lower()
        if done == "YES":
            print("Transaction Successful")
        elif done == "NO":
            print("Please Try Again")
            print("""
                        Name: GROUP SEVEN
                        Bank Name: Opay
                        Hotel Account Number: 09015400626
                        Please transfer the exact amount for seamless transaction           
                    """)
            done = input("Have you made the transaction: ").lower()
            
                                                            #RECEIPT

            print("*******************************RECEIPT*************************************")
            print("*******************************KING'S PALACE HOTELS************************")
            print("Name :",name)
            print("***************************************************************************")
            print("Address :", address)
            print("***************************************************************************")
            print("Check in date", checkInDate)
            print("***************************************************************************")
            print("Check in Time :",checkInTime)
            print("***************************************************************************")
            print("Expenses :",roomPrice + foodPrice)
            print("***************************************************************************")
            print("We Look Forward To Seeing You Again.")
            pass


        else:
                print("Invalid, Transaction failed.")
    else:
        print("Invalid Entry...")            


                                                #GYM OPTIONS
            
    print("********************GYM CENTER/BEAUTY PLACE**************************")
print()
print("GYM ACTIVITIES")
print("To use the Swimming pool ------#3500 per hour, input 1")
print("To use the Spa ----------------#4000 per hour, input 2")
print("To manicure and  Pedicure------#7000 per hour, input 3")
Choice = input("Enter your Choice: ")
hrs = int(input("how many hours: "))

if Choice == "1":
    G_Bprice = hrs * 3500
    print("Swimming pool",hrs,"hours: ",G_Bprice)
elif Choice == "2":
    G_Bprice = hrs * 4000
    print("Spa",hrs,"hours: ",G_Bprice)
elif Choice == "3":
    G_Bprice = hrs * 7000
    print("Manicure and Pedicure",hrs,"hours: ",G_Bprice)
else:
    print("Service Not avaliable.")
print("Total cost:room:",roomPrice,"+ food:",foodPrice,"+ Gym & Beauty:",G_Bprice,"=",roomPrice + foodPrice + G_Bprice)
    
    #PAYMENT METHOD

print()
    
pay = input("How would you like to make the payments?, cash or transfer: ").lower()
print("*********************OPAY**************************")
if pay == "cash":
    print("Give the cash to the Cashier")
elif pay == "transfer":
    print("Expected to pay : ",roomPrice + foodPrice + G_Bprice)
    print("""
                Name: GROUP SEVEN
                Bank Name: Opay
                Hotel Account Number: 09015400626
                Please transfer the exact amount for seamless transaction           
              """)
    done = input("Have you made the transaction: ").lower()
    if resp == "YES":
        print("Transaction Successful")
    elif resp == "NO":
        print("Please Try Again")
        print("""
                    Name: GROUP SEVEN
                    Bank Name: Opay
                    Hotel Account Number: 09015400626
                    Please transfer the exact amount for seamless transaction           
                """)
        done = input("Have you made the transaction: ").lower()
        pass
    else:
        print("Invalid, Transaction failed.")
else:
    print("Invalid Entry.")
print()
 
                                                #RECEIPT

print("*******************************RECEIPT*************************************")
print("*******************************KING'S PALACE HOTELS************************")
print("Name :",name)
print("***************************************************************************")
print("Address :",address)
print("***************************************************************************")
print("Check in date :",checkInDate)
print("***************************************************************************")
print("Check in Time :",checkInTime)
print("***************************************************************************")
print("Expenses :",roomPrice + foodPrice + G_Bprice)
print("***************************************************************************")
print("We Look Forward To Seeing You Again.")



