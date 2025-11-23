# 기본 방식 

squares = []
for i in range(10):
    squares.append(i * i)
print(squares)

#리스트 컴프리헨션(한줄의 코드로 매우 간결하게)
# [표현식 for 항목 in 리스트]
squares_comp = [i * i for i in range(10)]
print(squares_comp)

# 조건문도 추가 가능
# [표현식 for 항목 in 리스트 if 조건]
even_squares = [i * i for i in range(10) if i % 2 == 0]
print(even_squares)