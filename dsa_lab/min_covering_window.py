"""Find the shortest substring containing all target characters with multiplicity."""

from collections import Counter

def minimum_window(text,target):
    if not target:
        return ""
    need=Counter(target)
    missing=len(target)
    left=0
    best=(0,len(text)+1)
    for right,char in enumerate(text):
        if need[char]>0:
            missing-=1
        need[char]-=1
        while missing==0:
            if right-left+1<best[1]-best[0]:
                best=(left,right+1)
            old=text[left]
            need[old]+=1
            if need[old]>0:
                missing+=1
            left+=1
    return text[best[0]:best[1]] if best[1]<=len(text) else ""


def test():
    assert minimum_window("ADOBECODEBANC","ABC")=="BANC"
    assert minimum_window("a","aa")==""


if __name__ == "__main__":
    test()
