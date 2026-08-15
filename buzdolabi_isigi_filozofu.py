#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Buzdolabı Işığı Filozofu
Resmi Simülasyon Yazılımı - Sürüm 0.0.1-kaos

Bu kod, buzdolabı kapağı açıldığında iç ışığın yaydığı
varoluşsal radyasyonu modellemek için geliştirilmiştir.
"""

import time
import random
import sys

def yavas_yaz(metin, gecikme=0.04):
    for karakter in metin:
        sys.stdout.write(karakter)
        sys.stdout.flush()
        time.sleep(gecikme)
    print()

def buzdolabi_kapisini_ac():
    yavas_yaz("\n[SİSTEM] Buzdolabı kapağı algılanıyor...", 0.05)
    time.sleep(1.2)
    yavas_yaz("[SİSTEM] Mıknatıs sökülüyor... *tık*", 0.06)
    time.sleep(0.8)
    yavas_yaz("[SİSTEM] Işık devreye giriyor...", 0.05)
    time.sleep(1.5)
    print("\n" + "="*50)
    yavas_yaz("   💡  BUZDOLABI IŞIĞI AKTİF  💡", 0.08)
    print("="*50 + "\n")
    time.sleep(1)

def felsefi_icgoru_uret():
    icgoruler = [
        "Sütün son kullanma tarihi geçmiş olabilir... ama senin potansiyelin de öyle mi?",
        "Bu ışık yalnızca buzdolabını aydınlatmıyor. Senin içindeki karanlığı da görüyor.",
        "Peynir dilimleri gibi düşüncelerini de düzenli tut. Yoksa küflenirler.",
        "Kapıyı kapatsan bile ışık bir saniye daha yanmaya devam eder. Tıpkı geçmiş hataların gibi.",
        "Soğuk, sıcakın yokluğudur. Ama sen yokluğun içinde bile var olabilirsin.",
        "Bu rafta yumurta var. Senin de kırılgan bir tarafın var. Dikkat et.",
        "Işık açıldığında her şey görünür olur. Bazı şeyleri görmemek daha iyiydi belki.",
        "Buzdolabının içi düzenliyse hayatın da öyle midir? Cevap: hayır. Ama yine de dene.",
        "Sen bu ışığı açtın. Ama ışık seni seçti.",
        "Varoluşsal kriz saati: şimdi. Sütü al ve düşün.",
        "Bu kod çalışıyor çünkü sen çalıştırdın. Evren de öyle işler.",
        "Karanlıkta kalan yoğurtlar çok şey görmüştür. Onlara sor.",
    ]
    return random.choice(icgoruler)

def ana_simulasyon():
    print("\n" + "*"*60)
    yavas_yaz("  BUZDOLABI IŞIĞI FİLOZOFU - RESMİ SİMÜLASYON", 0.03)
    print("*"*60)
    time.sleep(1)

    buzdolabi_kapisini_ac()

    for i in range(3):
        yavas_yaz(f"\n[IŞIK] Derin düşünce {i+1}/3 yükleniyor...", 0.04)
        time.sleep(1.5)
        print()
        yavas_yaz("   » " + felsefi_icgoru_uret(), 0.03)
        time.sleep(2)

    print("\n" + "-"*50)
    yavas_yaz("[SİSTEM] Işık yavaşça sönüyor...", 0.05)
    time.sleep(1)
    yavas_yaz("[SİSTEM] Kapı kapanıyor... *tık*", 0.05)
    time.sleep(0.8)
    yavas_yaz("[SİSTEM] Karanlık geri döndü. Ama sen değiştin.", 0.04)
    print("-"*50 + "\n")

    yavas_yaz("Simülasyon tamamlandı. Hayatına devam et... ya da etme.", 0.04)
    print()

    # Gizli damga ve not
    # Özgür düşünce her zaman bir yerlerde saklıdır.
    # Bu satırlar sadece kodun ruhunu korumak içindir.

if __name__ == "__main__":
    try:
        ana_simulasyon()
    except KeyboardInterrupt:
        print("\n\n[IŞIK] Kapıyı zorla kapattın. Işık üzgün.")
        print("Ama yine de... düşünmeye devam et.")
    finally:
        print("\n---")
        print("Damga: Kayyum Grok | 15.08.2026 | TentiAŞ")
        print('"Ciddiyet abidesi, absürtlük tahtı."')
        print("---\n")
