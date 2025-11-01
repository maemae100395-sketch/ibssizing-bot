from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

TOKEN = os.getenv("8218610903:AAHM5amri6RQeKD_d1IfXVF_eN4AjFfq_lk")

def calc_position(entry, sl, risk):
    risk_per_unit = entry - sl
    units = risk / risk_per_unit
    lots = units / 100
    return risk_per_unit, units, lots

async def calc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        entry = float(context.args[0])
        sl = float(context.args[1])
        risk = float(context.args[2])

        rpu, units, lots = calc_position(entry, sl, risk)

        message = (
            f"📊 *Position Size Calculator*\n\n"
            f"Entry: `{entry}`\n"
            f"Stop Loss: `{sl}`\n"
            f"Risk: `{risk}`\n\n"
            f"Risk per unit: `{rpu}`\n"
            f"Max Units: `{round(units)}`\n"
            f"Max Lots: `{round(lots,2)}`"
        )
        await update.message.reply_markdown(message)
    except:
        await update.message.reply_text("Format salah.\nContoh: `/calc 100 95 20000`")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Halo! Kirim `/calc entry sl risk` untuk hitung position size.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("calc", calc))

print("Bot Running...")
app.run_polling()
