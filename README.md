# El Takibiyle Fare Kontrolü

Web kamerası ve MediaPipe ile işaret parmağınızın ucunu takip edip fare imlecini ona göre hareket ettirir.

## Gereksinimler

- Python 3.9 – 3.12
- Web kamerası
- Linux'ta X11 oturumu (`pyautogui` Wayland'de çalışmayabilir)

## Kurulum

```bash
git clone https://github.com/onur5770/mouse-el-takip.git
cd mouse-el-takip
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Kullanım

```bash
python main.py
```

- Elinizi kameraya gösterin; imleç **işaret parmağı ucunu** takip eder.
- Çıkmak için kamera penceresindeyken **`q`** tuşuna basın.

## Notlar

- `pyautogui.FAILSAFE` kapalıdır (köşeye gidince durmaz). Çıkış için `q` kullanın.
- Kamera yanlış açılırsa `main.py` içindeki `cv2.VideoCapture(0)` değerini `1` yapın.
