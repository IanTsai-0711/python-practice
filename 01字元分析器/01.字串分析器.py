'''
輸入一段字串，分析這段字串的特性。

需求：
- 計算字串長度。
- 統計英文字母、數字、特殊符號的數量。
- 找出重複出現的字元。
- 找出出現次數最多的字元。
- 判斷字串是否為回文（例如 level）。

進階：找出所有字元分別出現幾次
'''


ina=input("請輸入一串字串：")
#字串長度
print("字串長度為：",len(ina))

#找出每個類別分別有多少
eng=0
num=0
ano=0
for char in ina:
  if char.isascii() and char.isalpha():
    eng+=1
  elif char.isdigit():
    num+=1
  else:
    ano+=1
print("英文字母數量為",eng,"，數字數量為",num,"，其他符號數量為",ano)


#找出重複出現的字元
again=list()

for char in ina:
  if char not in again:
    again.append(char)
again = [char for char in again if ina.count(char)>1]

print("重複的字元為",again)

#找出出現次數最多的字元
maxnum=0
maxword=""
for char in ina:
  if ina.count(char)>maxnum:
    maxword=char
    maxnum=ina.count(char)
  elif ina.count(char)==maxnum and char not in maxword:
    maxword+=char
    maxnum=ina.count(char)
print("出現次數最多的字元為",maxword)

#判斷字串是否為回文
i=0
inb=""
while i < len(ina):
  inb+=ina[len(ina)-i-1]
  i+=1

if ina==inb:
  print("字串是回文。")
else:
  print("字串不是回文。")
