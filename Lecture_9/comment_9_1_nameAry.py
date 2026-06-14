from code_9_1_graphbase import*

nameAry = ['문별','솔라','휘인','쯔위','선미','화사']
print(' ',end=' ')
for v in range(G1.SIZE):
    print(nameAry[v],end=' ')
print()
for row in range(G1.SIZE):
    print(nameAry[row],end=' ')
    for col in range(G1.SIZE):
        print(G1.graph[row][col],end=' ')
    print()
print()