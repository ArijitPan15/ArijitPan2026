"""Reverse singly linked pointers iteratively, without allocating new nodes."""

from dataclasses import dataclass

@dataclass
class Node:
    value:int
    next:"Node | None"=None

def reverse(head):
    previous=None
    while head is not None:
        following=head.next
        head.next=previous
        previous,head=head,following
    return previous

def values(head):
    result=[]
    while head is not None:
        result.append(head.value)
        head=head.next
    return result


def test():
    assert values(reverse(Node(1,Node(2,Node(3)))))==[3,2,1]
    assert reverse(None) is None


if __name__ == "__main__":
    test()
