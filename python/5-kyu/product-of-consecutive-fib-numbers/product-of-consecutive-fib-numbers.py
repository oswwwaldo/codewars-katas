def product_fib(_prod: int) -> list[int | bool]:
    a, b = 0, 1
    
    # Keep advancing through consecutive Fibonacci numbers until a * b reaches or passes _prod
    while a * b < _prod:
        a, b = b, a + b
        
    return [a, b, a * b == _prod]
​
​
# def product_fib(_prod: int):
    
#     def f(n: int) -> tuple[int, int, bool]:
#         if n == 0: return 0
#         if n == 1: return 1
#         else: return f(n - 1) + f(n - 2)
    
​
#     if f(_prod) * f(_prod + 1) == _prod:
#         return [f(_prod), f(_prod+1), True]
#     else:
#         return [f(_prod), f(_prod+1), False]
​
​
# F(0) = 0
# F(1) = 1
# F(n) = F(n - 1) + F(n - 2)
​
# F(n) * F(n + 1) = prod
​
​
​
​
# 0 1 1 2 3 5 8 13 21 34 55 89 144 233 ...