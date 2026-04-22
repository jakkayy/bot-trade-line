# 🤖 Bot Trade

Crypto trading bot ที่ใช้ RSI + EMA200 เป็น strategy เทรด BTC/USDT บน Binance Testnet และแจ้งเตือนผ่าน LINE

## Features

- **Auto Trading** — เช็ค signal ทุก 60 วินาที และส่ง order อัตโนมัติ
- **RSI + EMA200 Strategy** — BUY เมื่อ oversold, SELL เมื่อ overbought
- **LINE Notification** — แจ้งเตือนทุกครั้งที่ BUY / SELL / Error
- **Trade Tracker** — บันทึกประวัติการเทรดและคำนวณ P&L

## โครงสร้างโปรเจกต์

```
bot-trade/
├── main.py                        ← จุดเริ่มต้น
├── requirements.txt
├── .env.example
└── src/
    ├── exchange/
    │   └── binance_client.py      ← ติดต่อ Binance API
    ├── strategy/
    │   └── rsi_strategy.py        ← RSI + EMA200 strategy
    ├── line/
    │   └── notify.py              ← ส่งแจ้งเตือน LINE
    └── tracker.py                 ← บันทึก trade + P&L
```

## Strategy

| สัญญาณ | เงื่อนไข |
|---|---|
| 🟢 BUY | RSI < 35 และ ราคา > EMA200 |
| 🔴 SELL | RSI > 65 และ ราคา < EMA200 |
| ⏸ HOLD | นอกเหนือจากเงื่อนไขข้างต้น |

## วิธีติดตั้ง

### 1. Clone และติดตั้ง dependencies

```bash
git clone <repo-url>
cd bot-trade
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. ตั้งค่า Binance Testnet API

1. ไปที่ [testnet.binance.vision](https://testnet.binance.vision)
2. Login ด้วย GitHub
3. กด **Generate HMAC-SHA256 Key**
4. เปิด permission: TRADE + USER_DATA
5. คัดลอก API Key และ Secret Key

### 3. ตั้งค่า LINE Messaging API

1. ไปที่ [LINE Developers Console](https://developers.line.biz/)
2. สร้าง Provider → Channel → **Messaging API**
3. คัดลอก **Channel Access Token**
4. เพิ่ม bot เป็นเพื่อน แล้วหา **User ID** จาก Basic settings

### 4. สร้างไฟล์ .env

```bash
cp .env.example .env
```

แก้ไขใส่ค่าจริง:

```env
BINANCE_API_KEY=your_api_key
BINANCE_SECRET=your_secret
USE_TESTNET=true

LINE_CHANNEL_ACCESS_TOKEN=your_token
LINE_USER_ID=Uxxxxxxxxxxxxxxxx

SYMBOL=BTC/USDT
TIMEFRAME=1h
TRADE_AMOUNT_USDT=10
```

### 5. รัน

```bash
python main.py
```

## ตัวอย่าง Log

```
2026-04-22 10:00:00 [INFO] Bot เริ่มทำงาน | BTC/USDT | 1h
2026-04-22 10:00:01 [INFO] Signal: HOLD | RSI=52.3 neutral
2026-04-22 11:00:01 [INFO] Signal: BUY  | RSI=33.1 oversold + above EMA200
2026-04-22 11:00:02 [INFO] BUY | $94,230.00 | 0.000106 BTC
```

## ตัวอย่างแจ้งเตือน LINE

```
🚀 Bot เริ่มทำงาน
Symbol: BTC/USDT | Timeframe: 1h

🟢 BUY BTC/USDT
Price: $94,230.00
Amount: 0.000106 BTC
Reason: RSI=33.1 oversold + above EMA200
```

## ⚠️ คำเตือน

- **ใช้ Testnet ก่อนเสมอ** ก่อนเทรดด้วยเงินจริง
- Bot นี้เป็นตัวอย่างเพื่อการศึกษา ไม่ใช่คำแนะนำทางการเงิน
- การเทรด crypto มีความเสี่ยง อาจสูญเสียเงินลงทุนทั้งหมด
