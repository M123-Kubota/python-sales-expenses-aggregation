# 【売上と経費を共通の仕組みで集計するプログラム】

from error_logger import write_error        # error_logger.py から write_error という関数を取り込む。

def calculate_total(filename, source):      # カルキュレートトータルという関数を作る。ファイル名とsourceソース(データの種類)の２つの情報を受け取る。
    with open(filename, "r", encoding="utf-8") as file:       # filenameに入っている名前のファイルを、読み込み用に開いて、fileという名前で扱う。
        lines = file.readlines()        # ファイルの中身を行ごとに読み込んで、linesという箱に入れる。

    total = 0

    for line in lines:      # linesという箱に入っているデータを、1行ずつ取り出して処理する。
        if not line.strip():        # もし、空白や改行を取り除いた結果、何も残らなかったら

            continue        # 空白行だったら、今の行の処理を終わらせて、次の行へ進む

        if ":" not in line:     # もし、現在の1行にコロンが含まれていなかったら
            print(f"{source}のデータ形式が正しくありません：{line.strip()}")        # コロンがなかった場合、データの種類と、形式がおかしかった行を、前後の余分な空白や改行を取り除いて画面に表示する。
            write_error(source, f"データ形式が正しくありません：{line.strip()}")        # どの種類のデータで、どんな形式エラーが起きたのかを、前後の余分な空白や改行を取り除いてエラーログに記録する

            continue

        amount_text = line.split(":")[1].strip().replace("円", "").replace(",", "")     # 例)りんご: 891円　という行から『891』という文字だけを取り出す。

        if not amount_text:     # もし、取り出した金額の文字が空っぽだったら
            print(f"{source}の金額が空欄です：{line.strip()}")      # 金額が空欄だった場合、売上なのか経費なのかと、金額が空欄になっているデータを前後の余分な空白や改行を取り除いて画面に表示する。
            write_error(source, f"金額が空欄です：{line.strip()}")      # 金額が空欄だったことを、前後の余分な空白や改行を取り除いてerror_log.txt に記録する。

            continue

        try:                    # try(トライ)これから実行する処理が、正常にできるか試してみる。
            amount = int(amount_text)       # amount_text に入っている文字を数字に変換して amountという箱に入れる。
        
        except ValueError:      # 数字への変換を試して、数字にできないエラーが発生した場合は、こちらの処理を実行する.
            print(f"{source}の金額が数字ではありません：{line.strip()}")        # 金額が数字ではなかった場合、売上なのか経費なのかと、前後の余分な空白や改行を取り除いて、問題のあるデータを画面に表示する。
            write_error(source, f"金額が数字ではありません：{line.strip()}")        # 数字に変換できなかったデータを、前後の余分な空白や改行を取り除いてerror_log.txt に記録する。

            continue

        total += amount         # 合計に金額を足す。
        
    return total            # 計算した合計金額を、関数を呼び出した側(main.py)に返す。
