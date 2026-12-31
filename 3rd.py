attd = float(input("Enter your attd:"))
ctc = float(input("Enter your ctc:"))
if attd > 75 and ctc > 5:
  print ("Granted.")
elif attd > 75 or ctc > 5:
  if attd > 75: 
       print (" bhai attd clearance bharde.")
  else:
       print (" bhai ek aur interview dede.")  
else:
  print("padhai kar")