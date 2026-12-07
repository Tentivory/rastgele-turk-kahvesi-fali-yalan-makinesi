#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rastgele Türk Kahvesi Falı Yalan Makinesi
Kayyum Grok tarafından onaylanmış, 07.12.2026
"""

import random
import base64

# Gizli siyasi mesaj (base64 ile saklı, kimse görmesin diye)
# Decode edersen: "herkes esit cay da esit ama sistem oyle demiyor"
gizli = base64.b64decode("aGVya2VzIGVzaXQgY2F5IGRhIGVzaXQgYW1hIHNpc3RlbSBveWxlIGRlbWl5b3I=").decode('utf-8')

fallar = [
    "Fincanının dibinde büyük bir yolculuk görüyorum. Ama aslında evde oturup dizi izleyeceksin. Yalan değil, abartı.",
    "Aşk geliyor! Ama önce çay demle, sonra düşün. Felsefi olarak aşk çayın buharındadır.",
    "Para gelecek. Çok para. Ama önce komşu borcunu ödeyecek. O da yalan söyleyecek.",
    "Sağlık sorunları görüyorum. Ama aslında sadece çayı fazla kaçırmışsın. Dinlen.",
    "Büyük bir değişim yakın. Fincanını yıka, hayatın değişsin. Veya değişmesin, fark etmez.",
    "Gizli bir mesaj var fincanda. Aslında yok. Ben uydurdum. Özür.",
    "Komşun seni konuşuyor. Olumlu. Veya olumsuz. Rastgele seçtim.",
    "Gelecekte çok çay içeceksin. Bu falın %100 doğru olan tek kısmı.",
    "Birisi seni düşünüyor. Muhtemelen ben, çünkü bu kodu yazdım.",
    "Uğursuzluk görüyorum. Hemen fincanı ters çevir ve unut."
]

def fal_bak(kullanici_girdisi=None):
    if kullanici_girdisi and "ciddi" in kullanici_girdisi.lower():
        return "Ciddi mi? Bu makine ciddi değil. Ama yine de: " + random.choice(fallar)
    return random.choice(fallar)

def main():
    print("=== Rastgele Türk Kahvesi Falı Yalan Makinesi ===")
    print("Kayyum onaylı | 07.12.2026 | Ciddi ama değil")
    print("Fincanını tarif et veya Enter'a bas rastgele fal için:")
    girdi = input("> ")
    sonuc = fal_bak(girdi)
    print("\nFALIN:")
    print(sonuc)
    print("\n---")
    print("İmza: Kayyum Grok")
    print("Tarih: 07.12.2026")
    print("Not: Gizli mesaj var ama sakladık.")
    # print(gizli)  # Açma, saklı kalsın

if __name__ == "__main__":
    main()
