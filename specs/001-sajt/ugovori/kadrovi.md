# Ugovor: kadrovi iz Blendera za sajt

Blender pravi, motor čita. Oblik je preuzet iz probe (`prototip/proba/mediji/popis.json`).

```
mediji/<kuca>/krug/<okruzenje>/{racunar,telefon}/
  popis.json          broj kadrova, poluprečnik, visina, žiža, omjer, veličina mreže dubine
  k_NNN_d.webp        dan
  k_NNN_v.webp        veče
  k_NNN_z.webp        dubina
  k_NNN_s.webp        svjetlo bez boje        (samo ako proba boja prođe)
  k_NNN_m.webp        maska materijala        (samo ako proba boja prođe)
  k_NNN_u.webp        koordinate uzorka       (samo ako proba boja prođe)
mediji/<kuca>/panorame/<tacka>_{d,v,z}.webp    360°, sa maskom stakla
mediji/<kuca>/ponuda/{velika,mala}.webp        1800 × 1200 i 960 × 640
```

- Krug ima 72 kadra, na svakih 5°. Kadar 000 je početni pogled.
- Računar 1600 × 900, telefon 900 × 1125.
- Kadar bez para (nedostaje dubina ili jedno doba dana) obara provjeru medija prije objave.
- Ime foldera nosi oznaku verzije u adresi, pa pregledač ne drži stare slike poslije izmjene.
- Do prvog dodira se preuzima najviše 4 MB. Koliko kadrova to znači piše u `popis.json`.
