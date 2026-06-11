def solve():
    input_data = input().split()
    n = int(input_data[0])
    k = int(input_data[1])

    current_perm = []
    used = [False] * (n + 1)

    def backtrack():
        if len(current_perm) == k:
            print(*(current_perm))
            return
        
        for i in range(1, n + 1):
            if not used[i]:
                used[i] = True
                current_perm.append(i)
                
                backtrack()
                
                current_perm.pop()
                used[i] = False

    backtrack()

if __name__ == '__main__':
    solve()