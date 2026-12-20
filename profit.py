# 【利益が黒字・赤字・収支ゼロかを判定するプログラム】

def judge_profit(profit):       # judge_profit(ジャッジ・プロフィット：利益を判定する)
    if profit > 0:              # もし profit(プロフィット：利益)が0円より大きければ
        result = "黒字です"     # profit(利益)がプラスなら result(リザルト：結果) という箱に『黒字です』を入れる。
    elif profit == 0:           # profit(利益)が0円なら
        result = "収支はゼロです"   # profit(利益)が 0 なら result(リザルト：結果) という箱に『収支はゼロです』を入れる。
    else:                       # profit(利益)がプラスでも0円でもなければ(上記の条件以外なら)
        result = "赤字です"     # result(リザルト：結果) という箱に『赤字です』を入れる。

    return result       # return(リターン：処理結果を呼び出し元に戻す) result(判定結果) 判定した「黒字です」「収支はゼロです」「赤字です」のいずれかを、関数の外に返す
