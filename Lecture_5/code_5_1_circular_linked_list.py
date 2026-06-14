from code_5_base import*

current = node1
print(current.data,end= ' ')
while current.link != node1:
    current = current.link
    print(current.data,end=' ')