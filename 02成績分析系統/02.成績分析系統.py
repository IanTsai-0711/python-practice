'''
輸入多位學生的成績，完成統計。

需求：
- 可以持續輸入學生姓名與成績。
- 計算平均、最高、最低分。
- 排列成績排名。
- 判斷及格與不及格人數。
- 搜尋指定學生的成績。
練習重點：list、dict、append()、sort()、sorted()、sum()、max()、min()。

進階挑戰：將統計結果整理成表格輸出。


'''
import os

print(os.getcwd())   # 印出目前的起點（工作目錄）

all_score={}
check=""#確認使用者要使用甚麼功能
func=""
name=""
grade=0
stu_pass={}
stu_fail={}

def print_score(all_score, stu_pass, stu_fail):
    print(f"學生人數共{len(all_score)}人，目前資料中之學生與成績：")
    for name, score in all_score.items():
        print(f"姓名：{name} | 成績：{score} 分")
    print(f"最高分：{max(all_score,key=all_score.get)}，成績：{max(all_score.values())} 分 | 最低分：{min(all_score,key=all_score.get)}，成績：{min(all_score.values())} 分")
    for name, score in all_score.items():
        if score>=60:
            stu_pass[name]=score
        else:
            stu_fail[name]=score 
    stu_pass=dict(sorted(stu_pass.items(),key=lambda x:x[1],reverse=True))
    stu_fail=dict(sorted(stu_fail.items(),key=lambda x:x[1],reverse=True))
    print(f"\n及格的人數共有{len(stu_pass)}人，學生及其成績列表如下：")
    for name, score in stu_pass.items():
        print(f"姓名：{name} | 成績：{score} 分")
    print(f"\n不及格的人數共有{len(stu_fail)}人，學生及其成績列表如下：")
    for name, score in stu_fail.items():
        print(f"姓名：{name} | 成績：{score} 分")
    print("\n")

print("這是一套成績輸入系統，另修改(Modify)、查詢(Find)、輸出(Output)等功能。")
while func != "B":
    func=input("輸入學生姓名以新增一筆資料，或輸入\"M\"以修正當前資料、輸入\"F\"以查詢特定學生成績，輸入\"O\"以輸出當前資料，輸入\"B\"離開：")
    match func:
        case 'B':
            break
        case 'D':
            print_score(all_score, stu_pass, stu_fail)
            continue
        case 'M':
            while True:
                func=input("請輸入學生姓名來修改成績，輸入\"C\"回上一頁：")
                if func=="C":
                    break
                elif all_score.get(func)==None:
                    print("列表中無該名學生！")
                    continue
                else:
                    name=func
                    all_score[name]=int(input(f"您欲修改的學生名稱為\"{name}，\"，請輸入成績："))
                    all_score=dict(sorted(all_score.items(),key=lambda x: x[1],reverse=True))    #照成績排序
                    print("修正結果如下：")
                    print_score(all_score, stu_pass, stu_fail)
        case 'F':
            while True:
                func=input("請輸入學生姓名來查詢成績，輸入\"C\"回上一頁：")
                if func=="C":
                    break
                elif all_score.get(func)==None:
                    print("列表中無該名學生！")
                    continue
                else:
                    name=func
                    print(f"姓名：{func} | 成績：{all_score[name]} 分")
        case 'O':
            with open('成績/test.txt',"w",encoding="utf8") as f:
                for name, score in all_score.items():
                    f.write(f"姓名：{name} | 成績：{score} 分\n")
            print("檔案\"成績表\"已建立完成！")
        case _:
            name=func
            all_score[name]=int(input("請輸入成績：")) #新增一個name, score的dict組               
            all_score=dict(sorted(all_score.items(),key=lambda x: x[1],reverse=True))    #照分數排序
            print("\n新增完成。")
            print_score(all_score, stu_pass, stu_fail)
            continue
                    


        



print("結束")