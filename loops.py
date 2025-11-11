muffins = 10
cupcakes = 10

while True:
  item=input("Enter item bought (muffin/cupcake) or 0 to stop:")
  if item == "0":
    break
  elif item == "muffin":
    if muffins > 0:    # check for one or more muffinn
      muffins = muffins - 1
    else:  # no muffin
      print("Out of stock")
elif item == "cupcake":
    if cupcakes > 0: # check for one or more cupcake
       cupcakes = cupcakes - 1
    else: # when no cupcake
       print("Out of stock")

 # display remaining number of muffins and cupcakes  
print("muffins:",muffins, "cupcakes:",cupcakes)
        
        
      
 
