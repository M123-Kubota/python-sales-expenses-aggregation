# 【売上・経費のエラーを共通で記録するプログラム】

from datetime import datetime           # 日付と時刻を取り込む

def write_error(source, message):       # ライトエラーはエラーを記録する関数　source(ソース)エラーが発生した場所、message(メッセージ)エラーの内容
    error_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("error_log.txt", "a") as file:                # エラーが出たらerror_log.txtに追加保存する。
        file.write(f"{error_time} [{source}] {message}\n")
