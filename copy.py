# class ListNode:
#     def __init__(self,val):
#         self.val = val
#         self.next = None
# class LinkedList:
#     def __init__(self):
#         self.head = None
#
#     def __repr__(self):
#         vals = []
#         curr = self.head
#         while curr:
#             vals.append(str(curr.val))
#             curr = curr.next
#         return " - ".join(vals)
#
#     def append(self, val):
#         node = ListNode(val)
#         if not self.head:
#             self.head = node
#             return
#         curr = self.head
#         while curr.next:
#             curr = curr.next
#         curr.next = node
#
#     def prepend(self, val):
#         node = ListNode(val)
#         node.next = self.head
#         self.head = node
#
#     def delete(self, val):
#         if not self.head: return
#         if self.head.val == val:
#             self.head = self.head.next
#             return
#         curr = self.head
#         while curr.next:
#             if curr.next.val == val:
#                 curr.next = curr.next.next
#                 return
#             curr = curr.next
#     def update(self, index, val):
#         curr = self.head
#         for i in range(index):
#             if not curr: return False
#             curr = curr.next
#         if not curr:
#             return False
#         curr.val = val
#         return True
#
#     def insert(self, index, val):
#         if index == 0: return self.prepend(val)
#         if not self.head: return False
#         node = ListNode(val)
#         curr = self.head
#         for i in range(index - 1):
#             if not curr.next: break
#             curr = curr.next
#         node.next = curr.next
#         curr.next = node
#
#
#     def reverse(self):
#         prev = None
#         curr = self.head
#         while curr:
#             next_node = curr.next
#             curr.next = prev
#             prev = curr
#             curr = next_node
#         self.head = prev
#
#     def detect_cycle(self):
#         slow = self.head
#         fast = self.head
#         while fast and fast.next:
#             slow = slow.next
#             fast = fast.next.next
#             if slow == fast:
#                 return True
#         return False
#     def search(self, val):
#         curr = self.head
#         index = 0
#         while curr:
#             if curr.val == val:
#                 return index
#             index += 1
#             curr = curr.next
#         return -1
#
# head = LinkedList()
# num = int(input("Enter number of elements: "))
# for i in range(num):
#     n = int(input("Enter a number: "))
#     act = int(input("Choose action (1. Append 2. Prepend 3. Delete): "))
#     match act:
#         case 1:
#             head.append(n)
#         case 2:
#             head.prepend(n)
#         case 3:
#             head.delete(n)
#
# print(head)