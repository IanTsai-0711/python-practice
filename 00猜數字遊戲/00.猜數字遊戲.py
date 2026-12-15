import random
a=0
while a<4:
    ans="".join(random.sample("0123456789",4))
    a+=1

A = 0
B = 0
while A!=4:
    num = str(input("請輸入數字："))
    print("您輸入的數字是：\""+num+"\"，")
    if(len(set(num))!=len(num) or len(num)!=4):
        print('禁止輸入重複或非四位的數字！')
        continue
    A = 0
    B = 0
    for i in[0,1,2,3]:  
        if(num[i]==ans[i]):
            A+=1
        for j in[0,1,2,3]:
            if(i!=j and num[i]==ans[j]):
                B+=1
    print(A,"A",B,"B\n")

print("恭喜答對！正確答案為",ans,"！")
