
def electrical_dept():
    otp = int(input("kya samasya hai : "))
    match otp:
        case 1:
             vibhag ="apatkalin"
             chokzi = input("agar individual hain toh 'A' dabaye varna mohalle ke liye 'B' dabaye : ")
             #vibhag = "individual issue" if chokzi.upper() == 'A' else "pure Mohalle ka problem"

             if chokzi.upper() == 'A':
                 vibhag = "individual issue"
             elif chokzi.upper() == 'B':
                 vibhag = "pure Mohalle ka problem"
             else:
                 vibhag = "Invalid OTP 1" 
                 electrical_dept()
        case 2:
            vibhag ="chori-chakari"
        case 3:
            vibhag = "complaint"
        case 4:
            vibhag = "bill"
        case _ :
            print("Invalid OTP 2")  
            vibhag = "Invalid OTP 3"
            electrical_dept()  
    return vibhag


print(electrical_dept())


'''
def bijaliVibhag(otp):
    vibhag = "individual issue" if otp == 'a' else "pure Mohalle ka problem"    
    return vibhag

print(bijaliVibhag("b"))
'''

