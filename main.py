import cv2
import mediapipe as mp
import pyautogui

# Fare hareketlerindeki gecikmeyi ve güvenlik kesintisini kapatıyoruz
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0

# Kamera başlatma (0, varsayılan web kamerasını temsil eder)
cap = cv2.VideoCapture(0)

# MediaPipe el tespiti modülünü başlatma
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Ekran çözünürlüğünü alma
screen_width, screen_height = pyautogui.size()

while True:
    success, frame = cap.read()
    if not success:
        print("Kameradan görüntü alınamadı.")
        break

    # Hareketi aynalamak için görüntüyü yatay eksende çeviriyoruz
    frame = cv2.flip(frame, 1)
    frame_height, frame_width, _ = frame.shape
    
    # MediaPipe RGB formatında çalıştığı için renk uzayını dönüştürüyoruz
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Görüntüyü işleme ve elleri tespit etme
    result = hands.process(rgb_frame)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            # 8 numaralı nokta, işaret parmağının ucudur
            index_finger = hand_landmarks.landmark[8]
            
            # Kameradaki X ve Y oranlarını ekran çözünürlüğüne dönüştürüyoruz
            x = int(index_finger.x * screen_width)
            y = int(index_finger.y * screen_height)
            
            # Fareyi hesaplanan koordinatlara taşıyoruz
            try:
                pyautogui.moveTo(x, y)
            except Exception as e:
                pass

            # Ekranda eli çizdirme (Görsel doğrulama için)
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    # Kamera penceresini gösterme
    cv2.imshow("Fare Kontrol - Cikis icin 'q'ya basin", frame)

    # 'q' tuşuna basıldığında döngüyü kır
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Kaynakları serbest bırakma
cap.release()
cv2.destroyAllWindows()