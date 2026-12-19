# 1. What is Not Backtracking?
# We are following a recursive tree
# We reach a node where we understood that
# This node further can't give is answer
# So we dont execute further 
# And go back in recursive tree - That's Backtracking
# This is not actual backtracking

# 2. Parent: Recurssion [Choices + Decisions] [Answer at Leaf node]
# Childs: [Choices + Decisions]
#   |- Dynamic Programming [Solving for optimal solution] [Answer at root node] [DP = Recurssion + Memory]
#   |- Backtracking [Recurssion + Control] [What is asked: — All Combinations] [Answer is found at one path (one path is one combination)]
#   |- Divide and Conquere 

# 3. Pass by reference vs Pass by value
# String —> pass by value —> new string made in memory and original string remains as it is
# String —> pass by reference —> No new string is made original string is updated

# BACKTRACKING = CONTROLLED RECURSSION + PASS BY REFERENCE

# Controlled Recursion = Disqualifying a recurssive tree branch
#                           |- Because we identified that it wont take us to our destination

# Always Check
#   |- All recurssive states: Share same object [Undo while backtracking]
#   |- All recurssive states: Have their own copy of object [No need to undo]

