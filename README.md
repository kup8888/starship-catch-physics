# Starship Flight 15: Kule Yakalamasının Fiziği

[English](README.en.md)

SpaceX'in Starship Flight 15'te (Ship 42, 14 Kasım 2026, Starbase, Texas) gemiyi kule kollarıyla yakalamasının temel mekanik modeli. Hesaplar dört adımda ilerler: belly-flop'ta terminal hız, iniş yakması, kollara sıfır hızla ulaşma ve iki yakalama noktasında yük paylaşımı.

## İçerik

```
(video dosyası)       Animasyonun ekran kaydı
matematik-cozumu.md   Adım adım matematiksel çözüm (LaTeX)
math-solution.en.md   Matematiksel çözümün İngilizcesi
starship-notlar.pdf   Notların PDF hali (Türkçe)
hesap.py              Sonuçları yeniden üreten Python betiği
```

## Animasyon

Animasyonun ekran kaydı, depodaki video dosyasındadır. Animasyon dört adımı sırayla gösterir: belly-flop'ta terminal hız, iniş yakması, kollara sıfır hızla varış ve yakalama noktalarında yük paylaşımı.

## Formüllerin özeti

| Adım | Formül | Örnek sonuç |
|---|---|---|
| 1. Belly-flop | $v_t=\sqrt{2mg/(\rho C_d A)}$ | $60.3\ \mathrm{m/s}\approx 217\ \mathrm{km/sa}$ |
| 2. İniş yakması | $T=2mg$, $h=v_t^2/(2a)$, $t=v_t/a$ | $1.96\ \mathrm{MN}$, $185\ \mathrm{m}$, $6.15\ \mathrm{s}$ |
| 3. Kollara varış | $T=mg\Rightarrow a=0$ | $0.981\ \mathrm{MN}$ |
| 4. Yük paylaşımı | $F_{\mathrm{fit}}=mg/2$ | $0.49\ \mathrm{MN}$ (her nokta) |

Türetmelerin tamamı için [`matematik-cozumu.md`](matematik-cozumu.md) dosyasına bakın.

## Hesabı çalıştırmak

```bash
python3 hesap.py
```

Yalnızca Python 3 standart kütüphanesi gerekir.

## Varsayımlar

Kullanılan değerler örnek ve yuvarlaktır: $m=100\ \mathrm{t}$, $\rho=1.2\ \mathrm{kg/m^3}$, $C_d=1$, $A=450\ \mathrm{m^2}$. Sabit ivme ve sabit kütle varsayılmıştır. Ayrıntılar matematik çözümü dosyasının sonundadır.

## Kaynaklar

- Space.com: [Relive Starship's historic Flight 15](https://www.space.com/space-exploration/launches-spacecraft/relive-starships-historic-flight-15-with-our-best-photos-from-launch-and-mechazilla-tower-catch)
- PBS NewsHour: [SpaceX's Starship returns from orbit and is captured by launch pad arms](https://pbs.org/newshour/science/spacexs-starship-returns-from-orbit-and-is-captured-by-launch-pad-arms)
