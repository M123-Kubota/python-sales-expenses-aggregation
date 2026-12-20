# 【売上・経費の集計結果を自動確認するプログラム】

import unittest         # プログラムを自動確認する機能を取り込む

import os               # ファイルやフォルダを操作する機能を取り込む

from aggregation import calculate_total     # aggregation.py から合計を計算する関数を取り込む
from profit import judge_profit             # profit.py からjudge_profit(ジャッジ・プロフィット：利益を判定する関数)を取り込む


class TestAggregation(unittest.TestCase):    # 集計処理をテストする箱

    def setUp(self):                         # セットアップ：各テストの前に共通の準備をする
        self.file = open("test_data.txt", "w", encoding="utf-8")  # テスト用ファイルを作る

        self.addCleanup(os.remove, "test_data.txt")  # テスト終了後にファイルを削除する
        self.addCleanup(self.file.close)             # 削除する前にファイルを閉じる

    def test_sales_total(self):              # 売上の合計金額を確認する
        self.assertEqual(calculate_total("sales.txt", "売上"), 3423)        # assertEqual（アサート・イコール：2つの値が等しいか確認する）sales.txtを読み込んで売上を集計。計算結果が3,423円か確認。一致すればテスト成功。一致しなければ失敗。

    def test_expenses_total(self):           # 経費の合計金額を確認する
        self.assertEqual(calculate_total("expenses.txt", "経費"), 1250)

    def test_invalid_data(self):             # 不正なデータを確認する
        self.file.write("りんご: 100円\n壊れたデータ\nみかん: abc円\nケーキ: 200円\nぶどう:\n")
        self.file.close()

        self.assertEqual(calculate_total("test_data.txt", "テスト"), 300)

    def test_negative_amount(self):          # マイナス金額を確認する
        self.file.write("売上: 100円\n返品: -50円\n")
        self.file.close()

        self.assertEqual(calculate_total("test_data.txt", "テスト"), 50)

    def test_total_profit_is_positive(self):    # test_total_profit_is_positive（テスト・トータル・プロフィット・イズ・ポジティブ：合計利益がプラスか確認するテスト）
        sales = calculate_total("sales.txt", "売上")       # sales（セールス：売上）を集計する
        expenses = calculate_total("expenses.txt", "経費")  # expenses（エクスペンシズ：経費）を集計する

        profit = sales - expenses                         # sales(売上) - expenses(経費) で profit（プロフィット：利益）を計算する

        self.assertTrue(profit > 0)  # assertTrue（アサート・トゥルー：条件が正しいか確認する）利益が0より大きければテスト成功

    def test_profit_is_zero(self):   # 利益が0円の場合の判定テスト
        self.assertEqual(judge_profit(0), "収支はゼロです") #  assertEqual（アサート・イコール：2つの値が等しいか確認する）judge_profit（ジャッジ・プロフィット：利益を判定する関数）に“0”を渡して『収支はゼロです』になればテスト成功

    def test_profit_is_negative(self):  # 利益がマイナスの場合の判定テスト
        self.assertEqual(judge_profit(-100), "赤字です")    #  assertEqual（アサート・イコール：2つの値が等しいか確認する）judge_profit（ジャッジ・プロフィット：利益を判定する関数）に“-100”を渡して『赤字です』になればテスト成功

    def test_profit_is_positive(self):  # 利益がプラスの場合の判定テスト
        self.assertEqual(judge_profit(100), "黒字です")     # assertEqual（アサート・イコール：2つの値が等しいか確認する）judge_profit（ジャッジ・プロフィット：利益を判定する関数）に“100”を渡して『黒字です』になればテスト成功

    def test_profit_is_one(self):       # 利益が1円の場合の判定テスト
        self.assertEqual(judge_profit(1), "黒字です")     # assertEqual（アサート・イコール：2つの値が等しいか確認する）judge_profit（ジャッジ・プロフィット：利益を判定する関数）に“1”を渡して『黒字です』になればテスト成功

    def test_profit_is_minus_one(self): # 利益がマイナス1円の場合の判定テスト
        self.assertEqual(judge_profit(-1), "赤字です")    # assertEqual（アサート・イコール：2つの値が等しいか確認する）judge_profit（ジャッジ・プロフィット：利益を判定する関数）に“-1”を渡して『赤字です』になればテスト成功

    def test_comma_amount(self):    # カンマ付き金額の集計テスト
        self.file.write("商品A: 1,200円\n商品B: 800円\n")   # self.file.write（セルフ・ファイル・ライト：テスト用ファイルにデータを書き込む）
        self.file.close()           # self.file.close（セルフ・ファイル・クローズ：ファイルを閉じる）

        self.assertEqual(calculate_total("test_data.txt", "テスト"), 2000)  # assertEqual（アサート・イコール：2つの値が等しいか確認する）test_data.txtを読み込んで金額を集計。計算結果が2,000円か確認。一致すればテスト成功。一致しなければ失敗。

    def test_mixed_amount_format(self):     # カンマあり・なしが混在する金額の集計テスト
        self.file.write("商品A: 1,200円\n商品B: 800円\n商品C: 500円\n")   # self.file.write（セルフ・ファイル・ライト：テスト用ファイルにデータを書き込む）
        self.file.close()           # self.file.close（セルフ・ファイル・クローズ：ファイルを閉じる）

        self.assertEqual(calculate_total("test_data.txt", "テスト"), 2500)  # assertEqual（アサート・イコール：2つの値が等しいか確認する）カンマあり・なしの金額を集計。合計が2,500円ならテスト成功。
