marks=int(input("Enter your Marks (0-100)")) #input from user
if marks<0 or marks>100: #use of logical operators
    print("invalid marks")
elif marks>=90:
    print("A grade,Excellent peformance")
elif marks>=80:
    print("B grade,Very Good performance") 
elif marks>=70:
    print("C grade,Good but can do better")
elif marks>=50: #50 to 69 average
    print("D grade,Average need to improve")
else:
    print("Fail,better luck next time")             