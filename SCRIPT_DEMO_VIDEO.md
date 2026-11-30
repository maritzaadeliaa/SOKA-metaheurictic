# Panduan & Script Video Demo Simulasi SOKA
## Fokus: Spesifikasi Cluster & Bedah Lengkap 6 Grafik Hasil Simulasi

Dokumen naskah video demo untuk **Kelompok 3 (SOKA)**.  
Alur video langsung berfokus ke inti: **Setup Datacenter/VM $\rightarrow$ Bedah Tuntas 6 Grafik Hasil & Alasannya $\rightarrow$ Kesimpulan Rekomendasi**.

---

## 👥 Pembagian Peran (Orang 1 – 5)

| Peran | Bagian yang Dibahas | Objek Visual yang Ditampilkan |
|:---:|:---|:---|
| **Orang 1** | **Setup Lingkungan**: Datacenter, VM Heterogen, & Dataset | Slide Setup / Tabel README |
| **Orang 2** | **Grafik 1 & 2**: Makespan & Throughput (+ Alasannya) | `komparasi_makespan.png` & `komparasi_throughput.png` |
| **Orang 3** | **Grafik 3 & 4**: Total Cost & Resource Utilization (+ Alasannya) | `komparasi_total_cost.png` & `komparasi_utilization.png` |
| **Orang 4** | **Grafik 5 & 6**: Degree of Imbalance & Scheduling Time (+ Alasannya) | `komparasi_imbalance.png` & `komparasi_scheduling_time.png` |
| **Orang 5** | **Ringkasan Komparasi**: Matriks Keunggulan & Rekomendasi Akhir | Slide Tabel Komparasi & Rekomendasi |

---

## 🎬 Naskah Script Lengkap per Orang

### 👤 Orang 1
**Bagian: Pembuka Cepat & Setup Infrastruktur CloudSim**  
*Tampilan Visual:* Slide judul singkat lalu langsung tampilkan tabel Host, VM, dan Dataset di README/Slide.

> **Naskah:**
>  
> *"Halo semuanya, kami dari Kelompok 3 akan mendemonstrasikan hasil simulasi Task Scheduling pada CloudSim 3.0.3 yang membandingkan dua metaheuristik: **Tabu Search** dan **Flower Pollination Algorithm (FPA)**.*
>  
> *Sebelum masuk ke grafik hasil, lingkungan simulasi yang kami bangun terdiri dari:*
> - *2 Datacenter dengan 10 Host fisik (4 Host High Performance 3.000 MIPS dan 6 Host Standard 1.500 MIPS).*
> - *16 VM heterogen yang dibagi dalam 3 tier: 4 VM Compute (2.500 MIPS, tarif sewa 150 G$/s), 6 VM Standard (1.500 MIPS, 40 G$/s), dan 6 VM Light (800 MIPS, 18 G$/s).*
> - *Seluruh skenario diuji pada dataset riil Google Cloud Jobs (GoCJ 100 sampai 1.000 task) dan dataset Sintetik hingga 10.000 task.*
>  
> *Selanjutnya, rekan-rekan saya akan membedah keenam grafik hasil simulasi beserta alasan di balik kinerjanya."*

---

### 👤 Orang 2
**Bagian: Bedah Grafik 1 (Makespan) & Grafik 2 (Throughput)**  
*Tampilan Visual:* Tampilkan bergantian `results/grafik/komparasi_makespan.png` dan `results/grafik/komparasi_throughput.png`.

> **Naskah:**
>  
> *"Saya akan membahas metrik waktu eksekusi:*
>  
> *1. **Grafik Makespan (Waktu Selesai)**: Terlihat kurva Tabu Search konsisten berada di bawah FPA, yang berarti Tabu Search menyelesaikan seluruh task dengan waktu lebih singkat.  
> **Alasannya:** Tabu Search memiliki operator khusus bernama **Critical VM Move**. Setiap kali terjadi penumpukan beban di satu VM paling lambat (bottleneck), algoritma langsung memindahkan task dari VM tersebut ke VM lain yang longgar, sehingga batas makespan langsung terpangkas.*
>  
> *2. **Grafik Throughput (Task per Detik)**: Berbanding lurus dengan makespan, throughput Tabu Search lebih tinggi dibandingkan FPA.  
> **Alasannya:** Karena rumus Throughput adalah jumlah task dibagi waktu selesai (Makespan), maka efisiensi waktu Tabu Search otomatis membuat sistem mampu menyelesaikan volume task per detiknya secara lebih produktif."*

---

### 👤 Orang 3
**Bagian: Bedah Grafik 3 (Total Cost) & Grafik 4 (Resource Utilization)**  
*Tampilan Visual:* Tampilkan bergantian `results/grafik/komparasi_total_cost.png` dan `results/grafik/komparasi_utilization.png`.

> **Naskah:**
>  
> *"Berikutnya, mari kita lihat metrik biaya dan efisiensi sumber daya:*
>  
> *3. **Grafik Total Cost (Biaya Sewa VM)**: Pada grafik ini, Flower Pollination Algorithm (FPA) mampu bersaing sangat ketat dan sering kali menghasilkan total biaya sewa yang lebih hemat dibanding Tabu Search.  
> **Alasannya:** FPA menggunakan mekanisme **penyerbukan lokal (crossover 80%)**, yang secara acak dan fleksibel menukar penugasan task antarbunga. Hal ini mempermudah task dialihkan dari VM Compute yang bertarif mahal (150 G$/s) ke VM Standard atau Light yang jauh lebih murah (18–40 G$/s).*
>  
> *4. **Grafik Resource Utilization (Pemanfaatan CPU)**: Kedua algoritma sama-sama luar biasa dengan utilisasi di atas 97% hingga 99%.  
> **Alasannya:** Baik memori Tabu List pada TS maupun eksplorasi kawanan pada FPA berhasil mencegah terjadinya VM menganggur (idle). Beban kerja didistribusikan ke seluruh 16 VM secara aktif sepanjang siklus eksekusi."*

---

### 👤 Orang 4
**Bagian: Bedah Grafik 5 (Degree of Imbalance) & Grafik 6 (Scheduling Time)**  
*Tampilan Visual:* Tampilkan bergantian `results/grafik/komparasi_imbalance.png` dan `results/grafik/komparasi_scheduling_time.png`.

> **Naskah:**
>  
> *"Saya akan menjelaskan dua grafik krusial berikutnya:*
>  
> *5. **Grafik Degree of Imbalance (Ketimpangan Beban Antar-VM)**: Nilai Degree of Imbalance Tabu Search sangat stabil dan mendekati angka 0 (nol), sedangkan FPA memiliki sedikit fluktuasi.  
> **Alasannya:** Tabu Search selalu mengecek VM dengan beban kerja tertinggi dan terendah secara presisi di setiap iterasi, sehingga perbedaan waktu kerja antar-16 VM menjadi sangat seragam.*
>  
> *6. **Grafik Scheduling Time (Waktu Komputasi Algoritma)**: Pada grafik ini, FPA jauh lebih cepat dan konstan waktu komputasinya dibandingkan Tabu Search, terutama saat jumlah task melonjak hingga ribuan.  
> **Alasannya:** Tabu Search harus mengevaluasi seluruh ruang kandidat tetangga (neighborhood) dan mengecek status Tabu List di setiap langkah, sementara FPA menghitung generasi solusi berbasis rumus vektor matematis (Lévy flight) yang sangat ringan dan cepat dieksekusi."*

---

### 👤 Orang 5
**Bagian: Matriks Komparasi Akhir, Rekomendasi, & Penutup**  
*Tampilan Visual:* Tampilkan tabel ringkasan perbandingan atau Slide Kesimpulan akhir.

> **Naskah:**
>  
> *"Dari keenam grafik yang telah dibedah, kami dapat menarik kesimpulan dan rekomendasi penggunaan di industri komputasi awan:*
>  
> *1. **Pilih Tabu Search jika:** Sistem Anda memiliki Service Level Agreement (SLA) berbasis waktu yang sangat ketat (membutuhkan **Makespan minimum**) dan mengutamakan keseimbangan beban kerja yang merata di cluster.*
>  
> *2. **Pilih Flower Pollination Algorithm jika:** Sistem Anda menghadapi variasi workload dinamis skala besar dan prioritas utamanya adalah **penghematan biaya sewa (Total Cost)** dengan waktu penjadwalan yang instan.*
>  
> *Sekian demonstrasi dan bedah hasil simulasi dari Kelompok 3. Terima kasih."*

---

## 💡 Panduan Visual Saat Rekaman

1. **Orang 1:** Buka file `README.md` bagian tabel Host dan VM (atau Slide 3 web presentasi).
2. **Orang 2:** Buka gambar `results/grafik/komparasi_makespan.png` lalu beralih ke `komparasi_throughput.png`.
3. **Orang 3:** Buka gambar `results/grafik/komparasi_total_cost.png` lalu beralih ke `komparasi_utilization.png`.
4. **Orang 4:** Buka gambar `results/grafik/komparasi_imbalance.png` lalu beralih ke `komparasi_scheduling_time.png`.
5. **Orang 5:** Buka slide kesimpulan akhir di web presentation (`docs/index.html` slide 9) atau tabel perbandingan.
