### 단순 연결 리스트를 황용한 명함 관리 프로그램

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
    
def makeSimpleLinkedList(namePhone):
    global memory,head,current,pre
    printNodes(head)
    node = Node()
    node.data = namePhone
    memory.append(node)
    if head == None:
        head = node
        return
    
    if head.data[0] > namePhone[0]:
        node.link = head
        head = node
        return
    
    current = head
    while current.link != None:
        pre = current
        currnt = current.link
        if current.data[0] > namePhone[0]:
            pre.link = node
            node.link = current
            return
        
    current.link = node

## 전역 변수 선언 부분
memory = []
head,current,pre = None,None,None
dataArray = [["지민","010-1111-1111"],["정국","010-2222-2222"],["뷔","010-3333-3333"],["슈가","010-4444-4444"],["진","010-5555-5555"]]

## 메인 코드 부분
if __name__ == "__main__":
    
    for data in dataArray:
        makeSimpleLinkedList(data)
        
    printNodes(head)
    
    