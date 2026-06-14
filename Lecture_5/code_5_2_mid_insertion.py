from code_5_base import*

newNode = Node()
newNode.data = "재남"
newNode.link = node2.link # 정연 노드의 링크
node2.link = newNode

current = node1
print(current.data,end= ' ')
while current.link != node1:
    current = current.link
    print(current.data,end=' ')