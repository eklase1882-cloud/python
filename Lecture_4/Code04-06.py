class Node():
    def __init__(self):
        self.data = None
        self.link = None
        
def printNodes(start):
    current = start
    if current == None: # 수정: start가 None일 때만 종료해야 합니다.
        return 
    print(current.data, end=' ')
    while current.link != None:
        current = current.link
        print(current.data, end=' ')
    print()
    
def insertNode(findData, insertData):
    global memory, head, current, pre
    
    # 1. 맨 앞에 삽입
    if head.data == findData: 
        node = Node()
        node.data = insertData
        node.link = head
        head = node
        return
    
    # 2. 중간에 삽입
    current = head
    while current.link != None: # 수정: Node 클래스명이 아니라 None과 비교해야 합니다.
        pre = current
        current = current.link
        
        if current.data == findData:
            node = Node()
            node.data = insertData
            node.link = current
            pre.link = node # 수정: 불필요한 pre.link = current를 지우고 새 노드를 연결합니다.
            return
        
    # 3. 마지막에 삽입 (수정: while 반복문이 완전히 끝난 후 실행되어야 합니다)
    node = Node() 
    node.data = insertData
    current.link = node
        
## 전역 변수 선언 부분
memory = []
head, current, pre = None, None, None
dataArray = ["다현", "정연", "쯔위", "사나", "지효"]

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
        
    printNodes(head) # 출력: 다현 정연 쯔위 사나 지효 
    
    insertNode("다현", "화사")
    printNodes(head) # 출력: 화사 다현 정연 쯔위 사나 지효 
    
    insertNode("사나", "솔라")
    printNodes(head) # 출력: 화사 다현 정연 쯔위 솔라 사나 지효 
    
    insertNode("재남", "문별")
    printNodes(head) # 출력: 화사 다현 정연 쯔위 솔라 사나 지효 문별
