import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv
import os
import database

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

database.tablolari_olustur()

MENU = [["Gorevler", "Hava Durumu"], ["Doviz", "Notlar"]]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Merhaba! Ben senin asistan botun.\nNe yapmami istersin?",
        reply_markup=ReplyKeyboardMarkup(MENU, resize_keyboard=True)
    )

async def yardim(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Komutlar:\n"
        "/start - Botu baslat\n"
        "/yardim - Bu mesaji goster\n\n"
        "Butonlari kullanarak da islem yapabilirsin."
    )

async def mesaj(update: Update, context: ContextTypes.DEFAULT_TYPE):
    metin = update.message.text

    if metin == "Notlar":
        await update.message.reply_text(
            "Not islemleri:\n"
            "not ekle: YAZI - not kaydet\n"
            "notlarim - tum notlari goster\n"
            "not sil: ID - notu sil"
        )

    elif metin.lower().startswith("not ekle:"):
        not_metni = metin[9:].strip()
        if not_metni:
            database.not_ekle(not_metni)
            await update.message.reply_text("Not kaydedildi!")
        else:
            await update.message.reply_text("Not bos olamaz.")

    elif metin.lower() == "notlarim":
        notlar = database.notlari_getir()
        if notlar:
            yanit = "Notlarin:\n\n"
            for not_id, not_metni, tarih in notlar:
                yanit += f"#{not_id} - {not_metni}\n({tarih[:10]})\n\n"
            await update.message.reply_text(yanit)
        else:
            await update.message.reply_text("Hic notun yok.")

    elif metin.lower().startswith("not sil:"):
        try:
            not_id = int(metin[8:].strip())
            database.not_sil(not_id)
            await update.message.reply_text(f"#{not_id} silindi!")
        except ValueError:
            await update.message.reply_text("Gecersiz ID.")

    elif metin == "Gorevler":
        aw
