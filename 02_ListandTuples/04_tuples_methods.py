a = ("Rudalph", 7, False, "Gonsalves")

#When existing tuple is updated then new tuple is formed
#as tuples are immutable

count = a.count(7)
print(count)

index = a.index(7)
print(index)

# Directly add and removing the elements is not possible
# We first convert the tuple to list, update it and convert it back to tuple