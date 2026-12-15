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

import tkinter as tk
# 1. 建立主視窗
window = tk.Tk()
window.title("我的第一個視窗")
window.geometry("1200x600")  # 設定視窗寬x高

# 2. 放上文字標籤
label = tk.Label(window, text="哈囉！點看看下面的按鈕", font=("微軟正黑體", 12))
label.pack(pady=15)

# 3. 定義按鈕被點擊時要做的事
def on_click():
    label.config(text="你按到按鈕了！")

# 4. 建立按鈕並放上視窗
btn = tk.Button(window, text="點我一下", command=on_click, bg="#4CAF50", fg="white")
btn.pack(pady=10)

# 5. 放圖片（支援 .png / .gif；若要放 .jpg 需另外裝 Pillow 套件）
# img = tk.PhotoImage(file="你的圖片路徑.png")
# img_label = tk.Label(window, image=img)
# img_label.pack()

# 啟動視窗主迴圈
window.mainloop()
'''
import os
all_score={}
all_name={}
put={}#暫時放資料的
check=""#確認使用者要使用甚麼功能
func=""
name=""
grade=0


def print_score(all_score):
    print("目前列表中之學生成績：")
    for name, score in all_score.items():
        print(f"姓名：{name} | 成績：{score} 分")


while func != "B":
    func=input("這是一套成績輸入系統，提供展示(Display)、新增(Add)、修改(Modify)等功能。\n輸入\"D\"以展示目前資料，輸入\"A\"以新增一筆資料，輸入\"M\"以修正目前資料，輸入\"B\"以離開：")
    match func:
        case 'B':
            break
        case 'D':
            print_score(all_score)
            func=input("\n輸入\"C\"回上一頁，輸入任意鍵離開：")
            if func=="C":
                continue
            else:
                break
        case 'A':
            func=input("請輸入學生姓名，輸入\"C\"回上一頁：")
            if func=="C":
                continue
            else:
                name=func
                all_score[name]=int(input("請輸入成績：")) #新增一個name, score的dict組               
                all_score=dict(sorted(all_score.items(),key=lambda x: x[1]))    #照名字排序
                print("新增完成，目前列表中之學生成績：")
                for name, score in all_score.items():
                    print(f"姓名：{name} | 成績：{score} 分")
                func=input("\n輸入\"C\"回原列表，輸入任意鍵離開：")
                if func=="C":
                    continue
                else:
                    break
        case 'M':
            while all_score.get(func)!=True:
                func=input("請輸入學生姓名來修改成績，輸入\"C\"回上一頁：")
                if func=="C":
                    continue
                elif all_score.get(func)==None:
                    print("列表中無該名學生！")
                    continue
                else:
                    name=func
                    all_score[name]=input(f"您欲修改的學生名稱為\"{name}，\"，請輸入成績：")
                    all_score=dict(sorted(all_score.items(),key=lambda x: x[1]))    #照名字排序
                    print("修正結果如下：")
                    print_score(all_score)
                    


        



print("結束")