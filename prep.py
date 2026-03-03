import json
from deep_translator import GoogleTranslator

print("Orijinal veri okunuyor...")
dataset = []


with open("orijinal_ingilizce_veri.json", "r", encoding="utf-8") as f:
    for line in f:
        if line.strip(): 
            dataset.append(json.loads(line))


orneklem = dataset[:100]
magibu_verisi = []

cevirmen = GoogleTranslator(source='en', target='tr')

print("Çeviri ve Magibu ismini yerleştirme işlemi başlıyor (Bu işlem 1-2 dakika sürebilir)...")

for i, satir in enumerate(orneklem):
    eski_cevap = satir["output"]
   
    eski_cevap = eski_cevap.replace("ChatGPT", "Magibu").replace("OpenAI", "Magibu ekibi").replace("AI assistant", "Magibu").replace("language model", "Magibu")
    
    try:
        yeni_soru = cevirmen.translate(satir["instruction"])
        yeni_cevap = cevirmen.translate(eski_cevap)
        
        if yeni_cevap:
            yeni_cevap = yeni_cevap.replace("magibu", "Magibu").replace("MAGIBU", "Magibu")

        magibu_verisi.append({
            "instruction": yeni_soru,
            "input": "",
            "output": yeni_cevap
        })
    except Exception as e:
        continue
    
    if (i + 1) % 10 == 0:
        print(f"{i + 1}. satır başarıyla işlendi...")

with open("magibu_identity_ready.json", "w", encoding="utf-8") as f:
    json.dump(magibu_verisi, f, ensure_ascii=False, indent=2)

print("Harika! 'magibu_identity_ready.json' dosyası başarıyla oluşturuldu ve eğitime hazır.")