# 【売上・経費の集計結果を自動確認するプログラム】

import unittest         # プログラムを自動確認する機能を取り込む

from aggregation import calculate_total     # aggregation.py の中にある calculate_total(カルキュレイトトータル) という関数を取り込む

class TestAggregation(unittest.TestCase):    # 集計処理テストする箱の中にユニットテスト・テストケース(テスト用の基本機能)を入れる
    def test_sales_total(self):             # 売上の合計金額が正しいか確認する仕事
        self.assertEqual(calculate_total("sales.txt", "売上"), 3423)    # assertEqual（アサート・イコール：2つの値が等しいか確認する） sales.txt を読み込んで売上を集計。計算結果が3,423円か確認。一致すればテスト成功。一致しなければ失敗。

    def test_expenses_total(self):          # 経費の合計金額が正しいか確認する仕事
        self.assertEqual(calculate_total("expenses.txt", "経費"), 1250)     # assertEqual（アサート・イコール：2つの値が等しいか確認する） expenses.txt を読み込んで経費を集計。計算結果が1,250円か確認。一致すればテスト成功。一致しなければ失敗。

    def test_invalid_data(self):          # test_invalid_data（テスト・インヴァリッド・データ) 不正なデータを確認するテスト
        self.assertEqual(calculate_total("test_data.txt", "テスト"), 300)   # test_data.txt を読み込んで集計し、不正な形式のデータと数字以外の金額を読み飛ばした結果が300円になるか確認する。
