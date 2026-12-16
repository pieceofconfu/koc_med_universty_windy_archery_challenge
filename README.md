# Windy Archery Challenge

**Windy Archery Challenge**, **UNIV199 – Introduction to Programming with Python** dersi **Homework #5 (Subject: Functions)** kapsamında Python ile geliştirilmiş, metin tabanlı (terminal) bir okçuluk oyunudur. Oyuncu, her atışta rastgele rüzgâr sapmasının etkili olduğu bir hedef tahtasında bilgisayara karşı en yüksek puanı toplamaya çalışır.

---

## Oyun Kuralları ve Mekanikler

- **Tur ve Atış Sayısı:** Oyun `1` tur (`NUM_ROUNDS = 1`) ve her taraf için `2` atıştan (`SHOTS_PER_ROUND = 2`) oluşur.
- **Hedef Tahtası:** X ve Y koordinatları `[-10, 10]` aralığındadır (`MAX_COORD = 10`).
- **Girdi Doğrulama:** Kullanıcı `[-10, 10]` aralığı dışında bir koordinat girerse bir uyarı alır ve bir kez daha deneme hakkı tanınır. İkinci denemede de aralık dışında bir değer girilirse koordinat otomatik olarak `-10` veya `10` sınırına sabitlenir.
- **Rüzgâr Sapması:** Her atışta X ve Y eksenleri için ayrı ayrı `[-3, +3]` aralığında rastgele bir rüzgâr sapması (`wind_deviation = 3`) uygulanır. Bilgisayar da kendi rastgele nişan koordinatına aynı turdaki rüzgâr sapmasını ekler.
- **Puanlama (Manhattan Mesafesi):** İsabet noktası tahta sınırları içindeyse merkezden `(0, 0)` uzaklık `|x| + |y|` olarak hesaplanır:

| Bölge | Koşul | Puan |
| :--- | :--- | :---: |
| **Bullseye (Tam İsabet)** | Mesafe `= 0` | **25** |
| **İç Halka (Inner Ring)** | Mesafe `≤ 5` | **10** |
| **Dış Halka (Outer Ring)** | Mesafe `≤ 10` | **5** |
| **Iskalama / Tahta Dışı** | Mesafe `> 10` veya `|x| > 10` / `|y| > 10` | **0** |

---

## Depo Yapısı

| Dosya | Açıklama |
| :--- | :--- |
| `Windy Archery Challenge.py` | Oyunun tüm fonksiyonlarını ve ana akışını içeren Python 3 kaynak kodu. |
| `Hw05 Functions - Windy Archery Challenge.pdf` | Ödev yönergesi, fonksiyon gereksinimleri ve örnek terminal çıktıları. |
| `README.md` | Proje açıklama dokümanı. |

---

## Kod Mimarisi

`Windy Archery Challenge.py` üç temel fonksiyon üzerine kuruludur:

1. **`get_aim_input(max_coord)`**
   - Kullanıcıdan `aim_x` ve `aim_y` tam sayı koordinatlarını alır.
   - Aralık dışı değerlerde kullanıcıya bir ek hak verir; ihlal sürerse değeri `-max_coord` veya `max_coord` sınırına çeker.
2. **`calculate_score(x, y)`**
   - Koordinatın `[-10, 10]` hedef tahtası içinde olup olmadığını kontrol eder.
   - Tahta içindeyse `abs(x) + abs(y)` ile Manhattan mesafesini hesaplayarak puanı yazdırır ve döndürür.
3. **`main()`**
   - Oyuncu (`score_p`) ve bilgisayar (`score_c`) skorlarını başlatır.
   - `SHOTS_PER_ROUND` boyunca oyuncu ve bilgisayar atışlarını yönetir, rüzgâr sapmalarını uygular, ara toplamları gösterir ve sonunda kazananı (veya beraberliği) ilan eder.

---

## Gereksinimler ve Çalıştırma

Harici bir kütüphane gerekmez; yalnızca standart **Python 3** yeterlidir.

```bash
python "Windy Archery Challenge.py"
```
*(Linux/macOS sistemlerde `python3 "Windy Archery Challenge.py"` kullanabilirsiniz.)*

### Örnek Oynanış Akışı
1. Program başladığında 1. atış için `Enter Aim X (-10 to 10):` ve `Enter Aim Y (-10 to 10):` değerlerini girin.
2. Rüzgâr sapması uygulandıktan sonra isabet koordinatı, merkeze olan Manhattan mesafesi ve alınan puan ekrana yazdırılır.
3. Bilgisayar rastgele nişan alır ve skoru hesaplanır.
4. 2 atış tamamlandığında final skoru ve sonuç (`You win!`, `You Lost!` veya `It's a tie!`) gösterilir.

---

## Kod İncelemesi ve Bilinen Noktalar

Mevcut `Windy Archery Challenge.py` sürümünde geliştirilebilecek birkaç küçük nokta bulunmaktadır:

- **Fazladan çıktı satırı (`main`, satır 77 ve 86):** `calculate_score(...)` zaten isabet/tahta dışı mesajını yazdırdığı halde `main()` içinde her atıştan sonra koşulsuz olarak `"Hit at ... is not on the board"` satırı tekrar basılmaktadır (bilgisayar turunda ayrıca `hit_x_comp, hit_y_comp` yerine oyuncunun `hit_x, hit_y` değerleri yazdırılmaktadır).
- **Y koordinatı uyarı metni (`get_aim_input`, satır 31, 33, 36):** Y değeri aralık dışı girildiğinde tekrar isteme ve ceza mesajlarında `"Aim Y"` yerine `"Aim X"` yazmaktadır.
- **Kullanılmayan içe aktarma:** `import math` satırı kod içinde kullanılmamaktadır.
- **Girdi tipi güvenliği:** Tam sayı dışında bir metin girildiğinde `int(input(...))` çağrısı `ValueError` üretebilir.
