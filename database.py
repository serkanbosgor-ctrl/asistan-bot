import sqlite3

DB = "bot.db"

def baglanti():
    return sqlite3.connect(DB)

def tablolari_olustur():
    con = baglanti()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS notlar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            metin TEXT NOT NULL,
            tarih DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    con.commit()
    con.close()

def not_ekle(metin):
    con = baglanti()
    cur = con.cursor()
    cur.execute("INSERT INTO notlar (metin) VALUES (?)", (metin,))
    con.commit()
    con.close()

def notlari_getir():
    con = baglanti()
    cur = con.cursor()
    cur.execute("SELECT id, metin, tarih FROM notlar ORDER BY tarih DESC")
    notlar = cur.fetchall()
    con.close()
    return notlar

def not_sil(not_id):
    con = baglanti()
    cur = con.cursor()
    cur.execute("DELETE FROM notlar WHERE id = ?", (not_id,))
    con.commit()
    con.close()
