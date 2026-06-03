# Product Requirement Document (PRD)
## Optimasi Lokasi Vertiport Transportasi Udara Masa Depan di Kota Yogyakarta Berbasis SMCE-AHP dan Analisis Sensitivitas

---

## 1. Pendahuluan & Latar Belakang
Implementasi taksi udara (*flying taxi*) dan *delivery drone* di Kota Yogyakarta menghadapkan perencana wilayah pada kompleksitas ruang yang tinggi. Di satu sisi, terdapat kebutuhan konektivitas modern pada titik strategis ekonomi dan wisata (seperti Balaikota dan Malioboro). Di sisi lain, Yogyakarta terikat kuat oleh regulasi pelestarian kawasan cagar budaya yang ketat (seperti Tamansari dan Sumbu Filosofis Yogyakarta). 

Proyek ini bertujuan untuk menguji dan menilai sejumlah kandidat lokasi *vertiport* yang sudah tersedia (format `.shp`) menggunakan metode **Spatial Multi-Criteria Evaluation (SMCE)** yang dikombinasikan dengan **Analytical Hierarchy Process (AHP)** melalui komputasi NumPy/DSS, serta menerapkan **Analisis Sensitivitas (Sensitivity Analysis)** untuk menjamin kekokohan (*robustness*) keputusan akhir terhadap dinamika kebijakan daerah.

---

## 2. Tujuan Proyek
1. Mengevaluasi dan memberikan peringkat kelayakan terhadap sejumlah titik kandidat lokasi *vertiport* (`.shp`) di Kota Yogyakarta.
2. Mengintegrasikan parameter spasial murni (jarak, kepadatan, kelerengan) ke dalam model pengambilan keputusan multikriteria.
3. Melakukan analisis sensitivitas terhadap hasil keputusan guna menguji ketahanan peringkat kandidat lokasi saat terjadi pergeseran prioritas kebijakan (Budaya vs Keamanan vs Komersial).

---

## 3. Arsitektur Sistem & Alur Kerja (Workflow)
Sistem diselesaikan melalui pembagian dua fase utama untuk menjembatani analisis spasial (SIG) dan sistem pendukung keputusan (DSS) di lingkungan **Arch Linux**:
[ Data Spasial Mentah ]
    │
    ▼ (QGIS / GeoPandas)
[ Ekstraksi Nilai Spasial ke Titik Kandidat .shp ]
    │
    ▼ (Nilai Atribut Koordinat)
[ Aplikasi DSS / Skrip Python AHP ] ───► [ Matriks Perbandingan NumPy ]
    │
    ▼
[ Hasil Peringkat Alternatif ] ───► [ Simulasi Analisis Sensitivitas ]

---

## 4. Parameter Penilaian (Hierarki AHP)

Kriteria penilaian didominasi oleh ekstraksi data spasial permukaan, bukan sekadar data atribut tekstual statis:

### Kriteria 1: Keselamatan & Operasional (*Safety & Operational*)
*   **Kepadatan Bangunan Sekitar (Density):** Diolah menggunakan *Kernel Density Estimation (KDE)* pada data *building footprint* untuk mengidentifikasi zona aman operasi penerbangan rendah.
*   **Kelerengan Lahan (*Slope*):** Diambil dari data DEMNAS untuk memastikan syarat teknis geometris pendaratan yang datar.
*   **Jarak Aman Bencana (*Hazard Proximity*):** Nilai jarak zonasi dari potensi kebencanaan lokal.

### Kriteria 2: Aksesibilitas & Permintaan (*Accessibility & Demand*)
*   **Jarak ke Jaringan Jalan Utama (*Road Proximity*):** Hasil analisis jarak (*Euclidean Distance*) dari jalan arteri/kolektor untuk integrasi transportasi antarmoda.
*   **Jarak ke Pusat Kegiatan (*POI Proximity*):** Jarak spasial ke pusat tarikan perjalanan ekonomi dan wisata (Malioboro, Balaikota, Stasiun, Terminal).

### Kriteria 3: Batasan Budaya & Tata Ruang (*Heritage & Zoning Constraints*)
*   **Jarak dari Kawasan Inti Cagar Budaya (*Heritage Buffer*):** *Buffer* spasial dari cagar budaya ketat (Sumbu Filosofis, Kraton, Tamansari) untuk menghindari gangguan polusi akustik (getaran) dan polusi visual lanskap sejarah.
*   **Kesesuaian Pola Ruang (*Zoning Suitability*):** Nilai kesesuaian biner berdasarkan plotting koordinat terhadap Rencana Tata Ruang Wilayah (RTRW).

---

## 5. Kebutuhan Perangkat Lunak (Lingkungan Arch Linux)
Sistem dikembangkan menggunakan kapabilitas ekosistem open-source pada Arch Linux:
*   **QGIS (Quantum GIS):** Digunakan untuk melakukan *Spatial Join*, *Proximity Analysis*, *Kernel Density*, dan ekstraksi nilai raster ke titik kandidat vektor (`.shp`).
*   **Python Stack (`python-numpy`, `python-geopandas`, `python-rasterio`):** Digunakan untuk manipulasi array spasial dan perhitungan matematis matriks perbandingan berpasangan AHP (*eigenvector* & *Consistency Ratio*).
*   **DSS Platform (PriEsT / Ekosistem Python MCDA):** Perangkat lunak atau pustaka visualisasi untuk mengeksekusi analisis sensitivitas dinamis.

---

## 6. Skenario Analisis Sensitivitas (Sensitivity Analysis)

Hasil akhir keputusan harus disimulasikan dan dibahas berdasarkan 3 skenario pergeseran bobot kriteria global pada DSS:

| Skenario | Kriteria yang Dinaikkan Bobotnya | Target Analisis Pembahasan |
| :--- | :--- | :--- |
| **1. Heritage Priority** | Jarak Cagar Budaya & Pola Ruang (50% - 60%) | Menguji apakah kandidat di pusat kota tereliminasi/turun peringkat demi menjaga integritas visual & fisik warisan budaya UNESCO. |
| **2. Safety-First Priority** | Kepadatan Bangunan & Kelerengan | Menguji pergeseran peringkat ke wilayah yang lebih renggang penduduk demi meminimalisir risiko operasional vertiport. |
| **3. Market-Driven Priority** | Jarak ke POI Wisata & Jaringan Jalan | Menguji dominasi lokasi profitabel (seperti sekitar Malioboro/Stasiun) dengan mengabaikan restriksi ruang lainnya. |

---

## 7. Kriteria Keberhasilan Produk (Output Laporan)
1.  **Matriks Keputusan Valid:** Nilai *Consistency Ratio* (CR) pada pembobotan AHP awal harus < 0.1 (Konsisten).
2.  **Visualisasi Perubahan Peringkat (*Rank Reversal*):** Adanya grafik garis atau batang dinamis hasil analisis sensitivitas yang menunjukkan kapan suatu lokasi bergeser posisinya akibat perubahan bobot.
3.  **Kesimpulan Karakteristik Keputusan:** Laporan akhir mampu mendefinisikan apakah kandidat lokasi peringkat 1 bersifat **Robust** (tetap unggul di semua skenario) atau **Sensitive** (peringkat mudah berubah tergantung arah politik tata ruang pemerintah).

---

## 8. Daftar Data yang Harus Disiapkan (Data Requirements)

Berikut adalah daftar data yang diperlukan untuk menjalankan analisis SMCE-AHP dan Analisis Sensitivitas:

### A. Data Spasial (Format `.shp` / `.tif`)
1.  **Alternatif**: File `.shp` berisi titik koordinat kandidat lokasi vertiport.
2.  **Data Kepadatan**: File `.shp` *building footprint* Kota Yogyakarta (untuk analisis KDE).
3.  **Data Kelerengan**: File `.tif` DEMNAS (Digital Elevation Model Nasional) wilayah Yogyakarta.
4.  **Data Bencana**: File `.shp` zonasi risiko bencana lokal.
5.  **Data Aksesibilitas**: File `.shp` jaringan jalan arteri dan kolektor Kota Yogyakarta.
6.  **Data POI**: File `.shp` titik pusat kegiatan ekonomi, pemerintahan, dan wisata (Malioboro, Balaikota, dll).
7.  **Data Heritage**: File `.shp` batas kawasan cagar budaya, Sumbu Filosofis, dan zona inti Kraton.
8.  **Data Tata Ruang**: File `.shp` plot Rencana Tata Ruang Wilayah (RTRW) Kota Yogyakarta.

### B. Data Non-Spasial / Matriks
1.  **Matriks Perbandingan Berpasangan**: Input nilai penilaian ahli (*Expert Judgement*) untuk setiap pasangan kriteria (Skala Saaty 1-9).
2.  **Skenario Bobot**: Definisi persentase pergeseran bobot untuk 3 skenario Analisis Sensitivitas.
