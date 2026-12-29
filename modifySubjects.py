def modify():
	print("Enter What would you like to do: \n1.New Subject\n2.Delete Subject\n3.Add Sub Subject\n4.Add Sub Subject\n5.Return")


	while (True):
		choice = input("Enter your Choice:")
		
		try:
			choice = int(choice)
			break;
		except ValueError:
			print("enter a valid Command.")
		
		if choice == 1:
			newSubject()
			break;
		elif choice == 2:
			delSubject()
			break;
		elif choice == 3:
			addSubSubject()
			break;
		elif choice == 4:
			delSubSubject()
			break;
		elif choice == 5:
			break;
		else:
			print("enter a valid Command.")

#The Above Functions

#def newSubject():
#	with open("{
