# Max_Gomez

# three arrays to collect names, account numbers and balance
NamesArray = []
AccountnumbersArray = []
BalanceArray = []


# function to populate all three arrays with 5 values using loop. (inputs)
def PopulateArrays():

    for position in range(0, 5):

        # inputs and append them to each specific array. all within body of populate function
        name = input("Please enter a name: \n")
        NamesArray.append(name)

        account = input("Please enter an account number: \n")
        AccountnumbersArray.append(account)

        balance = input("Please enter a balance: \n")
        BalanceArray.append(balance)


# function that will find account details for user
def SearchAccount():

    accounttosearch = input("Please enter the account number to search: \n")

    # for loop
    for position in range(0, 5):

        # this will allow code to display correct name and balance.
        if (accounttosearch == AccountnumbersArray[position]):

            print("Name is: " + NamesArray[position])
            print(NamesArray[position] +
                  " account has the balance of : $" +
                  str(BalanceArray[position]))

            break

    # important to indent else condition here
    else:
        print("The account number not found!")


# automatic display menu function user will get to choose from
def displaymenu():

    print("**** MENU OPTIONS ****")
    print("Type P to populate accounts")
    print("Type S to search for account")
    print("Type E to exit")

    # input for user's choice
    response = input("Please enter your choice: \n")
    return response


# main body
choice = displaymenu()

# while condition not equal to !=
while (choice != ""):

    # if/elif conditions to help rely data of functions, depends on user's choice
    if (choice == "P"):

        # calls PopulateArrays function
        PopulateArrays()

    elif (choice == "S"):
        SearchAccount()

    elif (choice == "E"):
        print("Thank you for using the program.")
        print("Bye")
        break

    else:
        print("Invalid choice. Please try again!")

    # important last line of code within while condition.
    # if not included then some code will not work and run forever
    choice = displaymenu()
