print("hello world")
print('hello world')
# 출력해라 -> print
# 출력하라 의미를 표현을 다르게했을뿐이다.
# JAVA : System.IO.print.OUT("Hello world")
# C : printf("안녕하세요!\n");
# Python : print("안녕하세요")

# list
pos=[1,2,3,4,5,6]
# (변수명) = (데이터)

print(pos)

print("printing pos one by one:")
print(pos[5]) # n 번째자리? pos[n]
print(pos[4])
print(pos[3])
print(pos[2])
print(pos[1])
print(pos[0])

# print list using for loop
print("printing pos one by one using for loop:")
# for (int i = 0 ; i<6 ; i++){
#     print(pos[i])
# }

#반복한다. i가 pos 변수를 모두 돌때까지
for i in pos: # 반복문
    print("data:",i)



# dict
# [0,2,3,10]
dict0 = {'start':0,'end':2,'ready':3,'sample-grip':10}
dict1 = {
    'ready':[0,0,0,0,0,0],
    'grip':[1,1,1,1,1,1],
    'ungrip':[2,2,2,2,2,2],
    # "test": [3,3,3,3,3,3],
    }

print(dict1)

print("printing dict1 one by one:")
print(dict1["ready"])
print(dict1["grip"])
print(dict1["ungrip"])

print("printing dict1 one by one using for loop:")
for key in dict1.keys(): # dict1.keys() => ['ready','grip','ungrip']
    print(key, dict1[key])

for key, value in dict1.items():
    # dict1.items() => 
    # [
    #   ('ready',[0,0,0,0,0,0]),
    #   ('grip',[1,1,1,1,1,1]),
    #   ('ungrip',[2,2,2,2,2,2])
    # ]
    print(key, value)
