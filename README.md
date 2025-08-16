# Crypto Scalper Bot

Bot trading otomatis untuk Binance Futures dengan strategi scalping multi-pair.

## Cara jalanin di lokal
```bash
pip install -r requirements.txt
python bot.py
```

## Cara deploy ke Render.com
1. Upload repo ini ke GitHub
2. Buat Web Service baru di Render
3. Tambahkan Environment Variables:
   - `BINANCE_API_KEY`
   - `BINANCE_API_SECRET`
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `python bot.py`
