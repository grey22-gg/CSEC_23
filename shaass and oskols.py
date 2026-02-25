n = int(input())
birds = list(map(int, input().split()))
m = int(input())

for i in range(m):
    x, y = map(int, input().split())
    
    wire_idx = x - 1
    bird_pos = y
    
    birds_to_left = bird_pos - 1
    birds_to_right = birds[wire_idx] - bird_pos
    
    if wire_idx > 0:
        birds[wire_idx - 1] += birds_to_left
   
    if wire_idx < n - 1:
        birds[wire_idx + 1] += birds_to_right
        
    birds[wire_idx] = 0
    
for count in birds:
    print(count)
