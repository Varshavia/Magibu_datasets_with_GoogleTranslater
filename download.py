from datasets import load_dataset

print("veri seti iniyor...")

dataset = load_dataset("sts07142/llm-name-identity", split="train")
dataset.to_json("orijinal_ingilizce_veri.json", force_ascii=False)

print("veri seti indirildi ve orijinal_ingilizce_veri.json dosyasına kaydedildi.")

