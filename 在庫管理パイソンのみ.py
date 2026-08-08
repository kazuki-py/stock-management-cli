import os
import json

def save():#書き込み用関数（保存）
    with open("stocks.json", "w", encoding="utf-8") as file:
        json.dump(stocks, file, ensure_ascii=False, indent=4)

def load():#読み取り用関数（ロード）
    try:
        if os.path.exists("stocks.json"):
            with open("stocks.json", "r", encoding="utf-8") as file:
                return json.load(file)
        else:
            return {}
    except json.JSONDecodeError:
        print("データの読み込みに失敗しました")
        os.rename("stocks.json", "stocks_broken.json")
        print("壊れたデータをstocks_broken.jsonとして保存しました")
        return {}





def input_int(message):#数字入力時用関数
    while True:
        try:
            number = int(input(message))
            return number
        except ValueError:
            print("数字を入力してください")

def input_stock_data():#登録時入力データ関数    
    while True:  
        value = input_int("在庫数を入力してください")
        if value < 0:
            print("0以上の数字を入力してください")
        else:
            break
    while True:
        minimum = input_int("最低在庫数を入力してください")
        if minimum <= 0:
            print("1以上の数字を入力してください")
        else:
            break
    return value, minimum

def input_item():#商品名入力用関数 item=
    while True:
        item= input("商品名を入力してください").strip()
        if not item:
            print("文字を入力してください")
        else:
            break
    return item

def register():#商品登録
    item=input_item()
    if item in stocks:
        while True:
            answer=input_int(f"既に登録されていますが更新しますか？\n1.はい 2.いいえ 番号で選択してください")
            if answer!=1 and answer!=2:
                print("1か2で入力してください")
            elif answer==1:
                value, minimum = input_stock_data()
                stocks[item] = {"在庫": value,"最低在庫": minimum}
                print(f"{item}を更新しました")
                break
            else:
                print("メニュー画面に戻ります")
                break
    else:
        value, minimum = input_stock_data()
        stocks[item] = {"在庫": value,"最低在庫": minimum}
        print(f"{item}を登録しました")

def stock_in():#入庫
    item=input_item()
    if item in stocks:
        while True:
            add_value=input_int("入庫数量を入力してください")
            if add_value<=0:
                print("1以上の数字を入力してください")
            else:
                stocks[item]["在庫"]+=add_value
                print(f"現在の在庫：{stocks[item]["在庫"]}個")  
                break
    else:
        print("登録されていません")       

def stock_out():#出庫
    item=input_item()
    if item in stocks:
        while True:
            sub_value=input_int("出庫数量を入力してください")
            if sub_value<=0:
                print("1以上の数字を入力してください")
            elif sub_value>stocks[item]["在庫"]:
                print("在庫が不足しています")
            else:
                stocks[item]["在庫"]-=sub_value
                print(f"現在の在庫：{stocks[item]["在庫"]}個")  
                break
                
    else:
            print("登録されていません")     

def show_stocks():#在庫一覧
    if not stocks:
        print("商品が登録されていません")
    else:
        for item in stocks:
            print(f"{item}：在庫{stocks[item]['在庫']}個（最低在庫{stocks[item]['最低在庫']}個）")  

def show_low_stocks():#不足在庫一覧
    if not stocks:
        print("商品が登録されていません")
    else:
        found = False
        for item in stocks:
            if stocks[item]["在庫"]<=stocks[item]["最低在庫"]:
                print(f"{item}：在庫{stocks[item]['在庫']}個（最低在庫{stocks[item]['最低在庫']}個）")
                found=True
        if not found:
            print("在庫不足の商品はありません")

def delete_item():#商品削除
    item=input_item()
    if item in stocks:
        del stocks[item]
        print(f"{item}が削除されました")
    else:
        print("登録されていません")   

def edit_item():#商品情報変更
    item=input_item()
    if item not in stocks:
        print("登録されていません") 
    else:
        while True:
            number=input_int("1.在庫 2.最低在庫 番号で選択してください")
            if number!=1 and number!=2:
                print("1か2で入力してください")
            elif number==1:
                value=input_int("在庫数量を入力してください")
                if value<0:
                    print("0以上で入力してください")
                else:
                    stocks[item]["在庫"]=value
                    print(f"在庫数を変更しました.{item}：在庫{stocks[item]['在庫']}個（最低在庫{stocks[item]['最低在庫']}個）")
                    break
            elif number==2:
                minimum=input_int("最低在庫数量を入力してください")
                if minimum<=0:
                    print("1以上で入力してください")
                else:
                    stocks[item]["最低在庫"]=minimum
                    print(f"最低在庫数を変更しました.{item}：在庫{stocks[item]['在庫']}個（最低在庫{stocks[item]['最低在庫']}個）")
                    break


def delete_all():#全データ削除
    while True:
        answer=input_int(f"本当に全データを削除しますか\n1.削除 2.削除しない 番号で選択してください")
        if answer!=1 and answer!=2:
            print("1か2で入力してください")
        elif answer==1:
            stocks.clear()
            print("全データは削除されました")
            break
        else:
            print("メニュー画面に戻ります")
            break
        

        
stocks = load()
while True:
    print("=== 在庫管理 ===")
    print("1. 商品登録")
    print("2. 入庫")
    print("3. 出庫")
    print("4. 在庫一覧")
    print("5. 不足在庫一覧")
    print("6. 商品削除")
    print("7. 商品情報変更")
    print("8. 全データ削除")
    print("9. 終了")

    number=input_int("番号を入力してください：")

    if number==1:
        register()
        
    elif number==2:
        stock_in()

    elif number==3:
        stock_out()

    elif number==4:
        show_stocks()

    elif number==5:
        show_low_stocks()

    elif number==6:
        delete_item()

    elif number==7:
        edit_item()

    elif number==8:
        delete_all()

    elif number==9:
        save()
        print("終了します")
        break
    else:
        print("1～9を入力してください")
