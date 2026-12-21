'''
+==========+
| 1st CODE |
+==========+
'''
# Recursive Approach
que = "abc"
ans = []

def permutations(ip, op):
    if len(ip) == 0:
        ans.append(op)
        return

    for i in range(len(ip)):
        new_ip = ip[:i] + ip[i+1:]
        new_op = op + ip[i]

        permutations(new_ip, new_op)

permutations(que, "")
print(ans)


'''
+==========+
| 2nd CODE |
+==========+
'''
# Unique Permutations
# Recursive Approach
que = "aab"
ans = []

def permutations(ip, op):
    if len(ip) == 0:
        ans.append(op)
        return

    used = set()

    for i in range(len(ip)):
        if ip[i] in used:
            continue

        used.add(ip[i])

        new_ip = ip[:i] + ip[i+1:]
        new_op = op + ip[i]

        permutations(new_ip, new_op)

permutations(que, "")
print(ans)



'''
+==========+
| 3rd CODE |
+==========+
'''
# Backtracking
que = ['a', 'b', 'c']
ans = []
temp=[]

def permutations(que, temp=[]):
    if len(temp) == len(que):
        ans.append(temp[:])
        return
        
    for i in range(len(que)):
        if que[i] in temp:
            continue
        temp.append(que[i])
        permutations(que, temp)
        temp.pop()
        
permutations(que, temp)
print(ans)