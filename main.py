# 【売上・経費・利益をまとめて集計するプログラム】

from aggregation import calculate_total     # aggregation.py から、calculate_total という合計を計算する関数を取り込む。
from profit import judge_profit             # profit.py からjudge_profit(ジャッジ・プロフィット：利益を判定する関数)を取り込む

sales = calculate_total("sales.txt", "売上")        # 売上データを読み込んで、合計金額を sales という箱に入れる。

expenses = calculate_total("expenses.txt", "経費")      # 経費データを読み込んで、合計金額を expenses という箱に入れる。

profit = sales - expenses       # 売上 − 経費 の計算結果をprofit(利益)という箱に入れる。

result = judge_profit(profit)   # 利益の判定を profit.py に任せて、その結果を result(リザルト：判定結果を入れる箱) に入れる

print(f"売上：{sales:,}円 / 経費：{expenses:,}円 / 利益：{profit:,}円")

print(result)

with open("profit_report.txt", "w", encoding="utf-8") as file:
    file.write(f"売上：{sales:,}円 / 経費：{expenses:,}円 / 利益：{profit:,}円\n")      # 売上・経費・利益を profit_report.txt に書き込む
    file.write(f"判定結果：{result}\n")