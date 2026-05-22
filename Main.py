import asyncio
from fastapi import FastAPI, Request
import uvicorn
from telegram import Bot

# Production Authenticated Telegram Node
TOKEN = "8853381966:AAHxeJqw1wMb3FArejc7DJrSpu9SZa5ubE4"
FREE_CHANNEL = "@bythron_alpha_signals_free"
VIP_CHANNEL = "@yourvipchannel"  # Update with your VIP channel handle

app = FastAPI()
bot = Bot(token=TOKEN)

# Native loop handling to prevent runtime errors
try:
    loop = asyncio.get_running_loop()
except RuntimeError:
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

@app.get("/")
def home():
    return {"status": "Bythron Alpha Automation Engine Online"}

@app.post("/tradingview-webhook")
async def receive_webhook(request: Request):
    try:
        data = await request.json()
        print(f"📥 Signal Packet Captured: {data}")
        
        pair = data.get("pair", "UNKNOWN").upper()
        trade_type = data.get("type", "BUY/SELL").upper()
        entry = data.get("entry", "0.0")
        sl = data.get("sl", "0.0")
        tp1 = data.get("tp1", "0.0")
        tp2 = data.get("tp2", None)
        target_room = data.get("room", "free").lower()
        
        if target_room == "vip":
            chat_target = VIP_CHANNEL
            header = "👑 BYTHRON ALPHA VIP SIGNAL"
            tp_block = f"TP1: {tp1}\nTP2: {tp2 if tp2 else 'Open'}"
            footer = "🎯 Exclusive VIP Execution Asset Node."
        else:
            chat_target = FREE_CHANNEL
            header = "🔥 BYTHRON ALPHA FREE SIGNAL"
            tp_block = f"TP: {tp1}"
            footer = "⚠️ Risk Max 1%. Join VIP for multi-TP advanced loops."

        formatted_message = f"""{header}

PAIR: {pair}
TYPE: {trade_type}

ENTRY: {entry}
SL: {sl}

{tp_block}

{footer}"""

        loop.create_task(bot.send_message(chat_id=chat_target, text=formatted_message))
        return {"status": "success", "message": "Signal dispatched"}

    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
