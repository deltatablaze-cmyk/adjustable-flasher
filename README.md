<div align="center">

# Adjustable Flasher

### Flasher Sein 30 Mode Berbasis ESP8266 — Diatur Lewat WiFi dari HP

**by DeltaBlaze**

![Platform](https://img.shields.io/badge/platform-ESP8266-blue)
![Board](https://img.shields.io/badge/board-Wemos%20D1%20Mini-blue)
![Framework](https://img.shields.io/badge/framework-Arduino-teal)
![Modes](https://img.shields.io/badge/mode-30-orange)
![Control](https://img.shields.io/badge/kontrol-WiFi%20AP-green)

</div>

---

Firmware flasher sein **satu jalur untuk kedua sein** (kiri + kanan sekaligus)
yang berjalan di **Wemos D1 Mini (ESP8266)** dan diatur sepenuhnya lewat WiFi
dari HP — tanpa aplikasi tambahan, cukup browser.

Tidak ada tombol ON/OFF dan tidak ada tombol sein kanan/kiri: mode yang
dipilih langsung berjalan dan **tersimpan otomatis**, jadi setelah modul
mati lalu menyala lagi, mode terakhir langsung jalan kembali.

## Fitur

- **30 mode kedip** — Standar, Sugeng Rahayu (super cepat), Genit, Strobo,
  Blitz, Pulse, Fade, Idle, Blink Count, Heartbeat, Thunder Light, Firework,
  Mix, FIFO/FOFI Row, Advance, dan lainnya
- **Diatur lewat WiFi** — modul membuat Access Point sendiri, halaman kontrol
  terbuka otomatis (captive portal) di `192.168.4.1`
- **SSID & password WiFi bisa diganti** dari menu Pengaturan di HP dan
  tersimpan permanen
- **Parameter per mode** — kecepatan (10–250%), jumlah kedip, kedip
  minimum/maksimum, jumlah fade in/out, jumlah slow/long; tiap mode menyimpan
  pengaturannya sendiri-sendiri
- **UI neumorphic** putih-biru ala landing page, penuh animasi, dengan garis
  gelombang sebagai pengatur kecepatan dan preview lampu yang mengikuti mode
- **Output satu jalur** — pin **D1 + GND** menggerakkan modul MOSFET yang
  menyalakan kedua sein sekaligus
- **LED onboard sebagai indikator WiFi** — berkedip saat belum ada HP
  tersambung, menyala tetap saat WiFi tersambung
- **Reset mudah** — tahan tombol FLASH 5 detik saat modul menyala untuk
  mengembalikan WiFi ke bawaan

## Daftar Mode

| No | Mode | Pola | Yang Bisa Diatur |
|----|------|------|------------------|
| 1 | Standar | Kedip standar 50:50 | Kecepatan |
| 2 | Sugeng Rahayu | Kedip super cepat terus-menerus ala bus Sugeng Rahayu | Kecepatan |
| 3 | Genit | Kedip pendek beruntun lalu jeda | Kecepatan, jumlah kedip |
| 4 | Strobo | Strobo sangat cepat | Kecepatan |
| 5 | Blitz versi 1 | Semburan blitz lalu jeda panjang | Kecepatan, jumlah kedip |
| 6 | Blitz versi 2 | Dua grup blitz berurutan | Kecepatan, jumlah kedip |
| 7 | Pulse | Napas halus naik-turun | Kecepatan |
| 8 | LTS | Long lalu short | Kecepatan |
| 9 | STL | Short lalu long | Kecepatan |
| 10 | LTSS | Long, short, short | Kecepatan |
| 11 | SSTL | Short, short, long | Kecepatan |
| 12 | Fade In | Meredup masuk berulang | Kecepatan, jumlah kedip |
| 13 | Fade Out | Meredup keluar berulang | Kecepatan, jumlah kedip |
| 14 | Idle versi 1 | Napas sangat pelan | Kecepatan |
| 15 | Idle versi 2 | Dua kedip pelan, jeda panjang | Kecepatan |
| 16 | Idle versi 3 | Tiga kedip pelan, jeda panjang | Kecepatan |
| 17 | Idle versi 4 | Fade in, tahan, fade out | Kecepatan |
| 18 | Idle versi 5 | Kedip panjang pelan | Kecepatan |
| 19 | Idle versi 6 | Kedip acak santai | Kecepatan |
| 20 | Blink Count | Jumlah kedip naik dari min ke maks | Kecepatan, min & maks kedip |
| 21 | FI FO | Fade in lalu fade out terus | Kecepatan |
| 22 | Heartbeat | Detak jantung lub-dub | Kecepatan |
| 23 | Thunder Light | Kilatan petir tidak beraturan | Kecepatan |
| 24 | Firework | Kembang api: rapat, meledak, meredup | Kecepatan |
| 25 | Mix versi 1 | Campuran Standar, Genit, Strobo, FI FO | Kecepatan |
| 26 | Mix versi 2 | Campuran Blitz, Heartbeat, LTSS, Thunder | Kecepatan |
| 27 | FIFO Row | Fade in beberapa kali, lalu fade out | Kecepatan, jumlah fade in & out |
| 28 | FOFI Row | Fade out beberapa kali, lalu fade in | Kecepatan, jumlah fade out & in |
| 29 | Advance SL | Slow beberapa kali, lalu long | Kecepatan, jumlah slow & long |
| 30 | Advance LS | Long beberapa kali, lalu slow | Kecepatan, jumlah long & slow |

## Bahan

| Komponen | Keterangan |
|----------|------------|
| Wemos D1 Mini (ESP8266) | Otak flasher, menjalankan firmware ini |
| Modul MOSFET trigger | Menggerakkan lampu sein 12 V dari sinyal D1 |
| Step-down 12 V → 5 V | Menurunkan tegangan aki untuk D1 Mini |
| Lampu sein | Satu jalur untuk sein kiri + kanan |
| Sekring | Pengaman jalur positif aki |

## Perkabelan

![Diagram perkabelan Adjustable Flasher](docs/wiring.jpg)

| No | Sambungan |
|----|-----------|
| 1 | Pin **D1** D1 Mini → **TRIG** modul MOSFET (sinyal) |
| 2 | **GND** bersama: GND D1 Mini → GND modul MOSFET dan **OUT −** step-down |
| 3 | **OUT +** step-down (5 V) → pin **5V** D1 Mini |
| 4 | **Positif aki** bercabang ke **IN +** step-down dan **IN 12V (+)** modul MOSFET |
| 5 | **Rangka motor** (massa) ke **IN −** step-down dan **IN 12V (−)** modul MOSFET |
| — | **OUT** modul MOSFET → lampu sein (satu jalur untuk kedua sein) |

> **Peringatan penting**
>
> - Pin D1 hanya mengeluarkan **sinyal 3,3 V** (maks ±12 mA). **Jangan**
>   sambungkan D1 langsung ke lampu sein — board bisa rusak. D1 hanya masuk
>   ke TRIG modul MOSFET.
> - **Ukur output step-down dengan multimeter dan atur tepat 5,0 V** sebelum
>   disambungkan ke pin 5V D1 Mini. Jangan beri 12 V langsung ke D1 Mini.
> - Cek tanda **+/−** pada modul MOSFET fisikmu sebelum menyambung IN dan OUT.
> - Semua GND harus satu jalur (common ground): D1 Mini, modul MOSFET,
>   step-down, dan rangka motor.
> - Pasang sekring pada jalur positif aki.
> - Kelistrikan sein harus DC stabil. Relay tidak disarankan: mode
>   strobo/blitz/fade akan membuatnya cepat rusak dan fade tidak terlihat.

**Tes cepat tanpa lampu:** sambungkan D1 → resistor 220 Ω → LED → GND, atau
cukup perhatikan LED onboard sebagai indikator WiFi.

## Cara Flash

Ada dua cara: langsung dari HP pakai **ESP8266 Loader** (paling praktis,
tanpa komputer), atau dari komputer pakai **Arduino IDE**.

### Cara 1 — ESP8266 Loader (dari HP, via OTG)

Bahan: HP Android yang mendukung USB OTG, adapter/kabel OTG, kabel USB data,
dan file `firmware/DeltaFlasher-D1Mini.bin` yang sudah diunduh ke HP.

1. Install aplikasi **ESP8266 Loader** dari Google Play Store.
2. Sambungkan Wemos D1 Mini ke HP: D1 Mini → kabel USB data → adapter OTG → HP.
   Izinkan akses USB saat aplikasi memintanya.
3. Di aplikasi, pilih file **`DeltaFlasher-D1Mini.bin`**.
4. Atur parameter flash:
   - **Address / Offset:** `0x00000`
   - **Baud rate:** `115200` (kalau gagal, turunkan; jangan lebih tinggi
     kalau kabelnya panjang)
   - **Flash mode:** `DIO`
   - **Erase flash:** centang hanya untuk flash pertama / bersih-bersih —
     semua pengaturan tersimpan (mode, SSID, password) akan ikut terhapus.
     Untuk update firmware biasa, jangan dicentang agar pengaturan tetap.
5. Ketuk tombol **Flash / Program** dan tunggu sampai proses selesai 100%
   dan muncul keterangan sukses. Jangan cabut kabel di tengah proses.
6. Setelah selesai, tekan tombol **RESET** di D1 Mini (atau cabut-pasang
   kabel). LED onboard akan berkedip, tanda WiFi modul aktif dan menunggu HP
   tersambung.

> Kalau board tidak terdeteksi atau flash gagal mulai: tahan tombol
> **FLASH** di D1 Mini, tekan-lepas **RESET**, lalu lepas **FLASH** untuk
> masuk mode download, kemudian ulangi flash. Pastikan kabelnya kabel data
> (bukan kabel cas saja) dan fitur OTG di HP aktif.

### Cara 2 — Arduino IDE (dari komputer)

1. Install **Arduino IDE**, lalu tambahkan core ESP8266:
   - Buka **File → Preferences**, isi *Additional Boards Manager URLs* dengan:
     `http://arduino.esp8266.com/stable/package_esp8266com_index.json`
   - Buka **Tools → Board → Boards Manager**, cari **esp8266**, lalu install.
2. Sambungkan Wemos D1 Mini ke komputer dengan kabel USB data.
   (Kalau port tidak muncul, install driver **CH340** terlebih dahulu.)
3. Buka file **`DeltaFlasher.ino`** dari repo ini.
4. Atur menu **Tools**:
   - **Board:** `LOLIN(WEMOS) D1 R2 & mini`
   - **Port:** port COM / ttyUSB milik D1 Mini
   - **Upload Speed:** `460800`
   - **Flash Size:** `4MB (FS:2MB OTA:~1019KB)` atau bawaan board
5. Klik **Upload** (tombol panah kanan) dan tunggu sampai muncul
   *Done uploading*.
6. Board restart sendiri. LED onboard berkedip, tanda WiFi modul aktif dan
   menunggu HP tersambung. Tidak perlu library tambahan.

## Cara Pakai

1. Nyalakan modul. Modul membuat WiFi sendiri:
   - **SSID bawaan:** `DeltaFlasher`
   - **Password bawaan:** `12345678`
2. Sambungkan HP ke WiFi tersebut. Halaman kontrol biasanya terbuka sendiri
   (captive portal). Kalau tidak, buka browser ke **http://192.168.4.1**
3. Ketuk mode yang diinginkan — langsung aktif dan tersimpan.
   Garis melengkung di tengah bawah header adalah pengaturnya (tulisan di
   atas garis): garis pertama selalu **kecepatan**, garis berikutnya muncul
   sesuai mode (jumlah kedip, min/maks, fade in/out, slow/long).
4. Ikon **Settings di pojok kanan atas**: ganti nama WiFi (SSID) dan password,
   atur kecerahan maksimum, atau reset. Setelah WiFi disimpan, modul restart —
   sambungkan HP ke WiFi yang baru.
   - Kolom password dikosongkan = password lama tetap dipakai
   - Centang "Tanpa password" kalau WiFi mau dibuka tanpa password
   - Password minimal 8 karakter

**Lupa password WiFi?** Saat modul menyala, tahan tombol **FLASH** di board
selama **5 detik** → WiFi kembali ke bawaan (`DeltaFlasher` / `12345678`).

**LED onboard:** berkedip = belum ada HP tersambung ke WiFi modul;
menyala tetap = HP sudah tersambung.

## Struktur Proyek

```
.
├── DeltaFlasher.ino                  # Source untuk Arduino IDE
├── platformio.ini                    # Konfigurasi PlatformIO (env d1_mini)
├── src/
│   └── main.cpp                      # Source utama firmware
├── firmware/
│   └── DeltaFlasher-D1Mini.bin       # Firmware jadi, siap flash
├── docs/
│   └── wiring.jpg                    # Diagram perkabelan
├── preview-ui.html                   # Sumber UI web (bisa dibuka untuk preview)
├── tools/
│   └── embed-ui.py                   # Menanam UI ke firmware sebagai gzip
└── README.md
```

UI web ditulis di `preview-ui.html`, lalu ditanam ke firmware dalam bentuk
gzip (23 KB → ±7,5 KB) supaya ringan dikirim ESP8266. Setelah mengubah UI,
jalankan:

```bash
python3 tools/embed-ui.py
cp src/main.cpp DeltaFlasher.ino
```

lalu compile ulang.

## Spesifikasi Firmware

- Board: Wemos D1 Mini (ESP8266, 4 MB flash)
- Output: D1 (GPIO5, PWM 1 kHz) + GND, satu jalur
- Kontrol: WiFi Access Point + captive portal DNS + web server
- Penyimpanan: EEPROM (mode, parameter per mode, SSID, password, kecerahan)
- Ukuran: Flash ±32%, RAM ±39%

---

<div align="center">

**Adjustable Flasher** · Dibuat oleh **DeltaBlaze**

</div>
