# 入荷情報ブロック v2.0.0（JSON駆動）
- データ: shop/arrivals.json（入荷処理のたびに items の先頭へ1件追加。type=新商品/新色/再入荷/近日入荷予定）。画像は商品ページの shopimages の主画像、リンクは https://s.ntus.info/ のみ。
- 表示: block_v030.html（CSS+JS）。トップのテンプレートで #r_new の直前に挿入され、日付から60日で自動非表示。0件なら欄ごと出さない。
- 変更履歴: v2.0.0（2026-12-08）JSON駆動に変更。手貼りHTMLを廃止。
