"""Render bounded numeric data without injecting user strings into SVG or JS."""


def matrix(form):
    solution = form.solution
    source, target = form.cleaned_data["source"], form.cleaned_data["target"]
    path = {pos: k for k, pos in enumerate(solution.path)}
    moves = ["Start at two empty strings"]
    for (i, j), (ni, nj) in zip(solution.path, solution.path[1:]):
        if i == ni:
            label = f"Insert {target[j]!r}"
        elif j == nj:
            label = f"Delete {source[i]!r}"
        elif source[i] == target[j]:
            label = f"Keep {source[i]!r}"
        else:
            label = f"Replace {source[i]!r} with {target[j]!r}"
        moves.append(f"{label} · cost so far {solution.matrix[ni][nj]}")
    labels = ["∅", *source.replace(" ", "␣")]
    rows = [
        (labels[i], [(value, path.get((i, j))) for j, value in enumerate(row)])
        for i, row in enumerate(solution.matrix)
    ]
    return {
        "rows": rows,
        "columns": ["∅", *target.replace(" ", "␣")],
        "moves": moves,
        "end": len(moves) - 1,
    }


def skyline(form):
    if len(form.bars) > 60:
        return None
    best = form.best
    max_height = max(form.bars) or 1
    bars = []
    for i, height in enumerate(form.bars):
        size = round(180 * height / max_height, 4)
        bars.append((i, height, 50 * i, round(190 - size, 4), size))
    box = round(best.height * 180 / max_height, 4)
    return {
        "bars": bars,
        "width": len(bars) * 50,
        "area": best.area,
        "left": best.start * 50,
        "top": round(190 - box, 4),
        "height": box,
        "span": (best.stop - best.start) * 50,
        "count": best.stop - best.start,
        "level": best.height,
    }
