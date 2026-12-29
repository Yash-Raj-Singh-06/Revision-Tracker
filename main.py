
import csv
import openSubject
import path
import modifySubjects

serialno=0
MENU=""

with open("subjects.csv", newline="") as sub:
	subjects = list(csv.reader(sub)) 
	
	print("Name of available Subjects:")

	#The Menu
	for subject in subjects:
		serialno+=1
		MENU+=f"{serialno} {subject[0]}\n"

	#The Menu Loop
	while(True):
		path.clearScreen()
		print(MENU)

		choice = input(f"Enter which Subject would you Like to access[1-{serialno+2}({serialno+1} to exit)({serialno+2} to modify)]:") 
		try:
			choice = int(choice)
		except ValueError:
			print("enter a number")


		print(choice)
		print(serialno)

		if (( choice  > serialno+2) or ( choice  < 0)):
			print("Enter a valid Subject.")
		
		elif choice == serialno+1:
			exit()
		
		elif choice == serialno+2:
			modifySubjects.modify()
		
		else: 
			print("enter a valid choice")
#If a Subject is Selected
#openSubject.openSubject(choice,path,subjects)

