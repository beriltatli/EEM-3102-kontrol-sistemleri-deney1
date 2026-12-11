# Kontrol Sistemleri — Deney 1

<div align="center">

![MATLAB](https://img.shields.io/badge/MATLAB-R2016b%2B-0076A8?logo=mathworks&logoColor=white)
![Toolbox](https://img.shields.io/badge/Control_System_Toolbox-tf%20%C2%B7%20impulse%20%C2%B7%20step%20%C2%B7%20lsim-e67e22)
![Ders](https://img.shields.io/badge/ders-EEM_3102-6f42c1)
![Sistem](https://img.shields.io/badge/incelenen_sistem-5-2ea44f)

<img src="figures/durtu_basamak.png" alt="G1–G5 sistemlerinin 15 saniyelik dürtü ve basamak yanıtları" width="760">

</div>

```mermaid
flowchart LR
    A["Polinom<br/>katsayı vektörü"] --> B["tf(pay, payda)<br/>transfer fonksiyonu"]
    B --> C["impulse · step<br/>15 s"]
    B --> D["lsim<br/>2 V, 1 Hz sinüs"]
    C --> E["Zaman yanıtı<br/>yorumu"]
    D --> E
```

**Kontrol Sistemleri** dersi kapsamında hazırlanan 1. deneyin MATLAB çözümleri. Deneyde MATLAB'ın temel kullanımı, polinomların ve transfer fonksiyonlarının tanımlanması ile sistemlerin dürtü, basamak ve keyfi girişlere verdiği zaman yanıtlarının incelenmesi ele alınmaktadır.

## Deneyin Amacı

- MATLAB'da vektör ve matris oluşturmayı öğrenmek
- Polinomları katsayı vektörleriyle ifade etmek
- `tf` komutu ile transfer fonksiyonu modelleri oluşturmak
- `impulse`, `step` ve `lsim` komutlarıyla sistem yanıtlarını elde etmek ve yorumlamak

## Gereksinimler

- MATLAB (R2016b veya üzeri önerilir)
- **Control System Toolbox** (`tf`, `impulse`, `step`, `lsim` komutları için)

## Dosya Yapısı

### Föy Uygulamaları

| Dosya | İçerik |
|---|---|
| `Foy_1_Vektor_Matris.m` | Satır/sütun vektörü ve matris tanımlama |
| `Foy_2_Polinom_TransferFonksiyon.m` | Polinom tanıtma ve `tf` ile transfer fonksiyonu oluşturma |
| `Foy_3_SistemYaniti.m` | Örnek bir sistemin dürtü, basamak ve sinüzoidal giriş yanıtları |

### Sorular

| Dosya | İçerik |
|---|---|
| `Soru1_Polinomlar.m` | P1(s)–P4(s) polinomlarının katsayı vektörleriyle tanımlanması |
| `Soru2_TransferFonksiyonlari.m` | G1(s)–G5(s) transfer fonksiyonlarının oluşturulması |
| `Soru3_G1_Durtu_Basamak.m` … `Soru3_G5_Durtu_Basamak.m` | Her bir sistemin 15 saniyelik dürtü ve basamak yanıtları |
| `Soru4_Sinuzoidal_Giris.m` | G5(s) sistemine 2 V tepe, 1 Hz sinüzoidal giriş uygulanması |

## İncelenen Transfer Fonksiyonları

| Sistem | Transfer Fonksiyonu |
|---|---|
| G1(s) | −7 / (s + 25) |
| G2(s) | 3s / s² |
| G3(s) | (s² − 1) / (s³ + 8s²) |
| G4(s) | (2s³ + s² + 6) / (s⁵ + 14s² + 5s + 2) |
| G5(s) | (8s + 20) / (s⁴ + 6s³ + 13s² + 12s + 4) |

## Kullanılan Temel Komutlar

```matlab
p   = [1 0 0 2 -4];          % Polinom: s^4 + 2s - 4
G   = tf([1 2], [1 3 2]);    % Transfer fonksiyonu: (s + 2) / (s^2 + 3s + 2)

impulse(G, Tfinal);          % Dürtü yanıtı
step(G, Tfinal);             % Basamak yanıtı
lsim(G, u, t);               % Keyfi giriş u(t) için yanıt
```

## Sonuçlar

Aşağıdaki grafikler `Soru3_G*_Durtu_Basamak.m` ve `Soru4_Sinuzoidal_Giris.m` betikleriyle aynı transfer fonksiyonları ve aynı süreler kullanılarak [`figures/plot_yanitlar.py`](figures/plot_yanitlar.py) ile (Python/SciPy) yeniden üretilmiştir.

### Soru 3 — Dürtü ve basamak yanıtları (15 s)

<img src="figures/durtu_basamak.png" alt="G1–G5 dürtü ve basamak yanıtları" width="100%">

| Sistem | Kutuplar | Kararlılık | Gözlem |
|---|---|---|---|
| G1(s) | −25 | Kararlı | Çok hızlı oturur; basamak yanıtı −7/25 = −0,28'e gider |
| G2(s) | 0 (sadeleşince 3s/s² = 3/s) | Sınırda kararlı (orijinde tek kutup) | Dürtü yanıtı sabit 3, basamak yanıtı 3t rampası |
| G3(s) | −8, 0, 0 | Kararsız (orijinde çift kutup) | Basamak yanıtı sınırsız büyür |
| G4(s) | 1,33 ± 2,08j, −2,30, −0,18 ± 0,33j | Kararsız (sağ yarı düzlemde iki kutup) | Salınımlı ve büyüyen yanıt (ölçek ~10⁷) |
| G5(s) | −1, −1, −2, −2 | Kararlı | Basamak yanıtı 20/4 = 5'e oturur |

### Soru 4 — G5(s) sinüzoidal giriş yanıtı (2 V tepe, 1 Hz)

<img src="figures/sinuzoidal.png" alt="G5 sistemine 2 V, 1 Hz sinüs girişi ve çıkış" width="100%">

G5(s) alçak geçiren bir sistem olduğu için 1 Hz'lik giriş çıkışta büyük ölçüde zayıflar; geçici yanıt söndükten sonra küçük genlikli bir sinüs kalır.

## Çalıştırma

1. Depoyu klonlayın:
   ```bash
   git clone https://github.com/beriltatli/kontrol-sistemleri-deney1.git
   ```
2. MATLAB'da klasörü çalışma dizini olarak açın.
3. İstediğiniz betiği çalıştırın, örneğin:
   ```matlab
   Soru3_G5_Durtu_Basamak
   ```

Her betik bağımsızdır; `clc; clear;` ile başladığı için herhangi bir sırada çalıştırılabilir.

