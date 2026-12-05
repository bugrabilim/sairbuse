"""Google Play mağaza görselleri: uygulama/magaza/play/ klasörüne yazar (Standartlar "Mobil yayın", Android).

- simge-512.png: marka kitindeki uygulama simgesi (marka/ikon-512.png), saydamlıksız.
- one-cikan-tr.png, one-cikan-en.png: "Öne çıkan görsel" 1024×500, paylaşım görselinden (marka/paylasim*.png).
- tr-*.jpg, en-*.jpg: telefon ekran görüntüleri 1080×1920 (9:16). Play uzun kenarın kısa kenarın iki katını
  geçmesine izin vermez; App Store görüntüleri (1290×2796) bu yüzden üstten 9:16 kırpılıp küçültülür.

Kullanım: python3 scripts/uygulama/play-gorseller.py
"""
from pathlib import Path

from PIL import Image

KOK = Path(__file__).resolve().parents[2]
CIKTI = KOK / "uygulama/magaza/play"
EKRAN = KOK / "uygulama/magaza/ekran"
ZEMIN = (14, 12, 11)  # gece teması zemini; simgenin saydam köşeleri bununla dolar


def simge() -> None:
    kaynak = Image.open(KOK / "marka/ikon-512.png").convert("RGBA")
    zemin = Image.new("RGBA", kaynak.size, ZEMIN + (255,))
    Image.alpha_composite(zemin, kaynak).convert("RGB").save(CIKTI / "simge-512.png", optimize=True)


def one_cikan() -> None:
    for dil, dosya in (("tr", "paylasim.png"), ("en", "paylasim-en.png")):
        g = Image.open(KOK / "marka" / dosya).convert("RGB")
        en, boy = g.size
        hedef_boy = round(en * 500 / 1024)
        ust = (boy - hedef_boy) // 2
        g = g.crop((0, ust, en, ust + hedef_boy)).resize((1024, 500), Image.LANCZOS)
        g.save(CIKTI / f"one-cikan-{dil}.png", optimize=True)


def ekranlar() -> None:
    for f in sorted(EKRAN.glob("*.jpg")):
        g = Image.open(f).convert("RGB")
        en, _ = g.size
        g = g.crop((0, 0, en, round(en * 16 / 9))).resize((1080, 1920), Image.LANCZOS)
        g.save(CIKTI / f"{f.stem}.jpg", quality=90, optimize=True)


if __name__ == "__main__":
    CIKTI.mkdir(parents=True, exist_ok=True)
    simge()
    one_cikan()
    ekranlar()
    for p in sorted(CIKTI.iterdir()):
        print(p.name, Image.open(p).size)
