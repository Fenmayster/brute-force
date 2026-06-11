import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    idx = 0
    while idx < len(input_data):
        N = int(input_data[idx])
        s = int(input_data[idx+1])
        
        tracks = []
        for i in range(s):
            tracks.append(int(input_data[idx + 2 + i]))
        
        idx += 2 + s
        best_sum = -1
        visited = set()
        
        suffix_sum = [0] * s
        if s > 0:
            suffix_sum[-1] = tracks[-1]
            for i in range(s-2, -1, -1):
                suffix_sum[i] = suffix_sum[i+1] + tracks[i]
        
        def backtrack(track_idx, current_sum):
            nonlocal best_sum
            
            if current_sum > best_sum:
                best_sum = current_sum
            
            if track_idx == s or current_sum == N:
                return
            
            if current_sum + suffix_sum[track_idx] <= best_sum:
                return
            
            state = (track_idx, current_sum)
            if state in visited:
                return
            visited.add(state)
            
            if current_sum + tracks[track_idx] <= N:
                backtrack(track_idx + 1, current_sum + tracks[track_idx])
            
            backtrack(track_idx + 1, current_sum)
        backtrack(0, 0)
        print(f"sum:{best_sum}")

if __name__ == '__main__':
    sys.setrecursionlimit(2000)
    solve()