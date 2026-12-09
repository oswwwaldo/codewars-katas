def count_by(x: int, n: int) -> list[int]:
    """
    Return a sequence of numbers counting by `x` `n` times.
    """
#     return [num for num in range(0, n) num * x]
    
    output: list[int] = []
    for num in range(1, n + 1):
        i = num * x
        output.append(i)
        
    return output
    
    