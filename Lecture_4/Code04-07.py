### 단순 연결 리스트의 노드 삭제 함수의 완성
## 클래스와 함수 선언 부분
class Node():
    def __init__(self):
        self.data = None
        self.link = None
        
def printNodes(start):
    current = start
    if current == None:
        return
    print(current.data,end=' ')
    while current.link != None:
        current = current.link
        print(current.data,end=' ')
    print()
    
def delNode(delData):
    global memory,head,current,pre
    
    if head.data == delData:
        current = head
        head = head.link
        del(current)
        return
    
    current = head
    while current.link != None:
        pre = current
        current = current.link
        if current.data == delData:
            pre.link = current.link
            del(current)
            return
        
## 전역 변수 선언 부분
memory = []
current,head,pre = None,None,None
dataArray = ["다현","정연","쯔위","사나","지효"]
    
## 메인 코드 부분
if __name__ == "__main__":
    node = Node()
    node.data = dataArray[0]
    head = node
    memory.append(node)
    
    for data in dataArray[1:]:
        pre = node
        node = Node()
        node.data = data
        pre.link = node
        memory.append(node)
    printNodes(head)
    
    delNode("다현")
    printNodes(head)
    
    delNode("쯔위")
    printNodes(head)
    
    delNode("지효")
    printNodes(head)
    
    delNode("재남")
    printNodes(head)
    
    
        
    
    
    
    