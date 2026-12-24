class LinkedList:
    
    def __init__(self):
        self.head=None
    
    def get(self, index: int) -> int:
        curr=self.head
        for _ in range (index):
            if curr==None:
                return -1
            curr=curr.next
        if curr==None:
            return -1
        return curr.val

    def insertHead(self, val: int) -> None:
        newNode=Node(val)
        newNode.next=self.head
        self.head=newNode

    def insertTail(self, val: int) -> None:
        newNode=Node(val)
        if self.head==None:
            self.head=newNode
            return
        curr=self.head
        while curr.next:
            curr=curr.next
        curr.next=newNode

    def remove(self, index: int) -> bool:
        if self.head==None:
            return False
        if index==0:
            self.head=self.head.next
            return True
        curr=self.head
        for _ in range (index-1):
            if curr.next==None:
                return False
            curr=curr.next
        if curr is None or curr.next is None:
            return False
        curr.next=curr.next.next
        return True

    def getValues(self) -> List[int]:
        res=[]
        curr=self.head
        while curr:
            res.append(curr.val)
            curr=curr.next
        return res
        
class Node:
    def __init__(self,val):
        self.val=val
        self.next=None