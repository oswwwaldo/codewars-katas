def delete_nth(order: list[int], max_e: int) -> list[int]:
​
    output: list[int] = []
    for num in order:
        if output.count(num) >= max_e:
            continue
        else:
            output.append(num)
    return output