#두개 이상의 리스트를 병렬로 묶어서 각 리슽의 같은 인덱스에 있는 
#요소들을 쌍으로 처리힘

names = ['홍길동', '김철수', '이영희']
ages = [30, 25, 28]

for name, age in zip(names, ages):
    print(f"{name}의 나이는 {age}세입니다.")