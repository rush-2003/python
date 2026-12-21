# Recurssion Subsets
arr = [1, 2, 3]

def subsets_recurssive(arr, temp):
    if len(arr) == 0:
        print(temp)
        return
    op1 = temp[:]
    op1.append(arr[0])

    op2 = temp[:]

    new_ip = arr[1:]

    subsets_recurssive(new_ip, op1)
    subsets_recurssive(new_ip, op2)
subsets_recurssive(arr, [])

# Backtracking Subsets
arr = [1,2,3]

def subsets_backtracking(arr, temp, i):
    if i == len(arr):
        print(temp)
        return
    
    temp.append(arr[i])
    subsets_backtracking(arr, temp, i+1)

    temp.pop()
    subsets_backtracking(arr, temp, i+1)

subsets_backtracking(arr, [], 0)
    

