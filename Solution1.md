# Matematiksel Çözüm: Starship Kule Yakalaması

Flight 15'te Ship 42'nin kule kolları tarafından yakalanması dört adımda modellenir. Hesaplar **örnek (yuvarlak) değerlerle** yapılmıştır ve bu değerler gerçek aracın birebir verileri değildir.

## Değerler ve semboller

| Sembol | Anlamı | Değer |
|---|---|---|
| $m$ | gemi kütlesi | $100\ \mathrm{t}=10^{5}\ \mathrm{kg}$ |
| $g$ | yerçekimi ivmesi | $9.81\ \mathrm{m/s^2}$ |
| $\rho$ | hava yoğunluğu | $1.2\ \mathrm{kg/m^3}$ |
| $C_d$ | sürükleme katsayısı | $1$ |
| $A$ | belly-flop'ta hava akımına dönük kesit alanı | $450\ \mathrm{m^2}$ |

Ağırlık: $mg = 10^{5}\times 9.81 = 981\,000\ \mathrm{N}=0.981\ \mathrm{MN}$ (yaklaşık 100 ton-kuvvet).

---

## 1. Belly-flop: sürükleme ağırlığı dengeler

Gövde yere paralel düşerken iki kuvvet vardır: aşağı yönde ağırlık $mg$, yukarı yönde hava direnci

$$
F_d=\tfrac12\,\rho\,C_d\,A\,v^2 .
$$

Hız arttıkça $F_d$ büyür. $F_d=mg$ olduğunda net kuvvet sıfır olur ($F_{\mathrm{net}}=0\Rightarrow a=0$) ve gemi sabit **terminal hızla** düşer:

$$
\tfrac12\rho C_d A\,v_t^2=mg
\quad\Longrightarrow\quad
v_t=\sqrt{\frac{2mg}{\rho\,C_d\,A}} .
$$

Sayılar:

$$
v_t=\sqrt{\frac{2\,(10^{5})(9.81)}{(1.2)(1)(450)}}
=\sqrt{\frac{1\,962\,000}{540}}
=\sqrt{3633.3}\approx 60.3\ \mathrm{m/s}.
$$

**Hız karşılığı:** $60.3\times 3.6\approx 217\ \mathrm{km/sa}$.

**Hava akışı.** Gemi her saniye $A\,v_t$ hacminde havayı yarar:

$$
\dot V=A\,v_t=450\times 60.3\approx 27\,135\ \mathrm{m^3/s},
\qquad
\dot m=\rho\,\dot V\approx 32\,562\ \mathrm{kg/s}\approx 32.6\ \mathrm{t/s}.
$$

**Momentum ve kinetik enerji:**

$$
p=m\,v_t=10^{5}\times 60.3=6.03\times 10^{6}\ \mathrm{kg\,m/s},
\qquad
E_k=\tfrac12 m v_t^2\approx 1.82\times10^{8}\ \mathrm{J}=182\ \mathrm{MJ}.
$$

---

## 2. Dönüş (flip) ve iniş yakması (landing burn)

Gemi dikey konuma geçip motorları ateşler. Yukarı yön pozitif alınırsa, itki $T$ ve ağırlık $mg$ için Newton'un ikinci yasası:

$$
m\,a_{\mathrm{net}}=T-mg
\quad\Longrightarrow\quad
a_{\mathrm{net}}=\frac{T}{m}-g .
$$

Yavaşlamanın büyüklüğünü yerçekimine eşit seçelim, $a_{\mathrm{net}}=g=9.81\ \mathrm{m/s^2}$ (yukarı yönlü):

$$
\frac{T}{m}-g=g
\quad\Longrightarrow\quad
T=2mg=2\times 981\,000=1\,962\,000\ \mathrm{N}\approx 1.96\ \mathrm{MN}.
$$

Hızı $v_t$'den $0$'a indirmek için sabit ivmeli hareket denklemleri ($v^2=v_t^2-2ah$ ve $v=v_t-at$, son hız $0$):

$$
h_{\mathrm{burn}}=\frac{v_t^2}{2\,a_{\mathrm{net}}}
=\frac{60.3^2}{2\times 9.81}\approx 185\ \mathrm{m},
\qquad
t_{\mathrm{burn}}=\frac{v_t}{a_{\mathrm{net}}}
=\frac{60.3}{9.81}\approx 6.15\ \mathrm{s}.
$$

185 m, kat başına yaklaşık 3.1–3.4 m ile 55–60 katlı bir binaya denk gelir.

**Enerji ve güç.** İş-enerji teoremine göre net kuvvet, $E_k$'yı $h_{\mathrm{burn}}$ boyunca söndürür:

$$
F_{\mathrm{net}}\,h_{\mathrm{burn}}=m\,a_{\mathrm{net}}\,h_{\mathrm{burn}}=\tfrac12 m v_t^2\approx 182\ \mathrm{MJ}.
$$

Ortalama frenleme gücü:

$$
P_{\mathrm{ort}}=\frac{E_k}{t_{\mathrm{burn}}}=\frac{182\ \mathrm{MJ}}{6.15\ \mathrm{s}}\approx 29.6\ \mathrm{MW}.
$$

Kontrol: $P_{\mathrm{ort}}=\tfrac12\,m\,a_{\mathrm{net}}\,v_t=\tfrac12(10^{5})(9.81)(60.3)\approx 29.6\ \mathrm{MW}$.

---

## 3. Kollara sıfır hızla ulaş

Kule kolları hizasına ($h_{\mathrm{arm}}$) gelindiğinde $v\to 0$ olmalıdır. Gemi ne yükselsin ne düşsün diye itki ağırlığa eşitlenir (motor, iniş yakmasındaki $2mg$'nin yarısına kısılır):

$$
T=mg=981\,000\ \mathrm{N}=0.981\ \mathrm{MN}
\quad\Longrightarrow\quad
a=0 .
$$

Hem $v=0$ hem $a=0$ olduğu için gemi havada asılı kalır.

---

## 4. İki yakalama noktası ağırlığı paylaşır

Kollar yakalama noktalarını kavradığında motor kapanır ($T=0$). Düşey denge ($\sum F_y=0$), iki nokta yükü eşit paylaşıyorsa:

$$
2\,F_{\mathrm{fit}}=mg
\quad\Longrightarrow\quad
F_{\mathrm{fit}}=\frac{mg}{2}=\frac{981\,000}{2}=490\,500\ \mathrm{N}\approx 0.49\ \mathrm{MN}.
$$

---

## Varsayımlar ve sınırlar

- Değerler örnek amaçlıdır; $\rho=1.2\ \mathrm{kg/m^3}$ deniz seviyesi yoğunluğudur ve gerçek düşüş boyunca irtifayla değişir.
- $185\ \mathrm{m}$ ve $6.15\ \mathrm{s}$ hesabı sabit ivme ve sabit kütle varsayar. Yakıt tüketimi ve iniş yakması sırasındaki hava direnci hesaba katılmaz.
- $F_{\mathrm{fit}}$ yükün iki noktaya **eşit ve düşey** dağıldığını varsayar. Gerçekte dinamik yükler ve hizalama bu dağılımı değiştirebilir.
- Yuvarlama: Metinde $v_t=60.3\ \mathrm{m/s}$ ile hesaplandı. Tam değer $60.28\ \mathrm{m/s}$ olduğundan `src/hesap.py` çıktısı son basamakta küçük farklar verebilir.
