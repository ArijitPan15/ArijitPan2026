"""Count four-connected regions of land in a rectangular grid."""

def islands(grid):
    if not grid:
        return 0
    rows,cols=len(grid),len(grid[0])
    if any(len(row)!=cols for row in grid):
        raise ValueError("ragged grid")
    seen=set()
    count=0
    for r in range(rows):
        for c in range(cols):
            if not grid[r][c] or (r,c) in seen:
                continue
            count+=1
            stack=[(r,c)]
            while stack:
                i,j=stack.pop()
                if not (0<=i<rows and 0<=j<cols) or (i,j) in seen or not grid[i][j]:
                    continue
                seen.add((i,j))
                stack.extend([(i+1,j),(i-1,j),(i,j+1),(i,j-1)])
    return count


def test():
    assert islands([[1,1,0],[0,1,0],[0,0,1]])==2
    assert islands([])==0


if __name__ == "__main__":
    test()
