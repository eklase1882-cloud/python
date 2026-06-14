from code_5_base import*

node2.link = node3.link
del(node3)

current = node1
print(current.data,end=' ')
while current.link != node1:
    current = current.link
    print(current.data,end=' ')