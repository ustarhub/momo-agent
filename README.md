# Momo Agent

社群發文代理人 — 從 Threads 真實素人推薦提煉 corpus,產出高熵度文案 + 留言。

## 在地跑

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 部署 Streamlit Cloud

1. Push 此 repo 到 GitHub(public)
2. 到 https://share.streamlit.io 連 repo
3. 在 Settings → Secrets 加密碼:
   ```toml
   APP_PASSWORD = "your-password-here"
   ```

## 4 個代理人

- **Momo** — 動態,可訓練新領域(僅本機,雲端 disabled)
- **Mom1** — 頭皮髮品(1383 則語料)
- **Mom2** — 貓砂寵物(667 則語料)
- **Mom3** — 醫美抗老(865 則語料)

## 功能

- 30 鉤子 × 12 結構 × 6 腔調 × 18 切角 × 20 收尾 × 4 種 CTA 風格
- 同 batch 100 篇雷同率 < 3%
- 字數從 30 → 800 字 6 檔可選
- 真 CTA + Hashtag 區可開關
