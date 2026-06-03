# Outline Presentasi: Optimasi Lokasi Vertiport Transport uma Depan di Kota Yogyakarta
**Metode: SMCE-AHP dengan Analisis Sensitivitas**

---

## Slide 1: Judul & Pendahuluan
*   **Judul**: Optimasi Lokasi Vertiport Transportasi Udara Masa Depan (UAM) di Kota Yogyakarta berbasis SMCE-AHP.
*   **Urgensi Kasus**: 
    *   Kebutuhan konektivitas modern (*flying taxi* & *delivery drone*).
    *   Konflik ruang antara kebutuhan ekonomi/wisata vs pelestarian cagar budaya (Sumbu Filosofis).
    *   Kebutuhan akan sistem pengambilan keputusan yang objektif, terukur, dan kokoh (*robust*).
*   **Tujuan**: Menentukan titik lokasi vertiport paling layak dengan mempertimbangkan aspek keselamatan, aksesibilitas, dan regulasi budaya.

---

## Slide 2: Metodologi & Alur Kerja (Workflow)
*   **Metode**: Spatial Multi-Criteria Evaluation (SMCE) dikombinasikan dengan Analytical Hierarchy Process (AHP).
*   **Alur Kerja**:
    1.  **Ekstraksi Spasial**: Pengambilan nilai dari berbagai layer GIS (Raster & Vector).
    2.  **Normalisasi**: Mengubah satuan yang berbeda (meter, derajat, dll) menjadi skala 0-1.
    3.  **Pembobotan AHP**: Menentukan prioritas antar kriteria menggunakan matriks perbandingan berpasangan.
    4.  **Agregasi Skor**: Mengalikan bobot dengan skor tiap alternatif.
    5.  **Analisis Sensitivitas**: Menguji ketahanan peringkat terhadap perubahan prioritas kebijakan.

---

## Slide 3: Perangkat Lunak & Lingkungan Pengembangan
*   **Bahasa & Library**: Python 3.x
    *   `GeoPandas`: Manajemen data spasial (vector).
    *   `Rasterio`: Analisis data raster (DEMNAS).
    *   `NumPy`: Perhitungan matriks AHP & Eigenvector.
    *   `Matplotlib/Seaborn`: Visualisasi hasil & peta.
*   **Data Source**: OpenStreetMap (OSM), DEMNAS, Data Administrasi Kota Yogyakarta.
*   **Sistem**: Arch Linux (Development Environment).

---

## Slide 4: Parameter Penilaian (Kriteria SMCE)
Jelaskan pertimbangan masing-masing parameter:
1.  **Kelerengan Lahan (Slope)**: Syarat teknis pendaratan harus datar (minim kelerengan).
2.  **Kepadatan Bangunan (Density)**: Mengurangi risiko hambatan udara dan risiko keselamatan penduduk sekitar.
3.  **Aksesibilitas Jalan (Roads)**: Memastikan integrasi antarmoda (last-mile connectivity).
4.  **Kedekatan dengan POI (Point of Interest)**: Mendekatkan vertiport ke pusat ekonomi dan wisata (Malioboro, dll).
5.  **Kawasan Cagar Budaya (Heritage)**: Menghindari dampak akustik dan visual pada zona inti budaya (Kraton, Sumbu Filosofis).

---

## Slide 5: Implementasi Sistem (Technical Architecture)
Jelaskan cara kerja script yang dibuat:
*   **`spatial_extractor.py`**: Menggunakan logika *Adaptive Mode*. Sistem secara otomatis mendeteksi file `.shp` atau `.tif` di folder `data/raw/`. Jika data ada, maka dihitung; jika tidak, kriteria tersebut diabaikan tanpa menghentikan program.
*   **`ahp_calculator.py`**: Mengimplementasikan metode *Eigenvector* untuk mendapatkan bobot dan menghitung *Consistency Ratio* (CR) guna memastikan penilaian ahli tidak kontradiktif.
*   **`sensitivity_analysis.py`**: Menghitung *Rank Reversal* dengan menggeser bobot kriteria secara dinamis untuk mensimulasikan perubahan kebijakan.
*   **`visualizer.py`**: Membuat peta kelayakan dengan *color scale* (Red-Yellow-Green) yang di-overlay pada batas administrasi Kota Yogyakarta.

---

## Slide 6: Hasil Analisis - Pembobotan AHP
*   **Matriks Perbandingan**: (Sebutkan bahwa matriks dibuat berdasarkan penilaian kepentingan relatif antar kriteria).
*   **Hasil Bobot (Baseline)**: 
    *   Tampilkan nilai bobot dari `analysis_results.log`.
    *   Contoh: "Kriteria Heritage memiliki bobot tertinggi karena faktor regulasi budaya di Yogyakarta yang sangat ketat."
*   **Consistency Ratio (CR)**: Sertakan nilai CR (contoh: 0.0000). Jelaskan bahwa CR < 0.1 berarti hasil penilaian konsisten dan valid.

---

## Slide 7: Hasil Analisis - Peringkat Alternatif
*   **Data**: Referensi ke `output/final_scores.csv`.
*   **Interpretasi**:
    *   Sebutkan Alternatif ID yang menduduki peringkat 1, 2, dan 3.
    *   Jelaskan mengapa lokasi tersebut unggul (misal: "Alternatif X unggul karena memiliki jarak aman dari cagar budaya namun tetap dekat dengan akses jalan").

---

## Slide 8: Visualisasi Spasial (The Map)
*   **Gambar**: Masukkan `output/final_suitability_map.png`.
*   **Penjelasan**:
    *   **Warna Hijau**: Lokasi paling optimal (Sangat Layak).
    *   **Warna Merah**: Lokasi tidak layak.
    *   **Highlight**: Perhatikan bagaimana titik-titik terbaik tersebar di wilayah studi Kota Yogyakarta.

---

## Slide 9: Analisis Sensitivitas & Ketahanan Keputusan
Sajikan perbandingan hasil peringkat antar skenario secara definitif berdasarkan data di `analysis_results.log`:
1.  **Scenario Baseline**: Sajikan peringkat awal sebagai baseline/benchmark utama pengambilan keputusan.
2.  **Scenario Heritage Priority**: Analisis pergeseran peringkat saat bobot kriteria Heritage ditingkatkan secara signifikan. Identifikasi alternatif yang naik atau turun peringkatnya akibat prioritas pelestarian budaya.
3.  **Scenario Market-Driven**: Analisis pergeseran peringkat saat aksesibilitas dan POI diprioritaskan untuk mengejar profitabilitas ekonomi.
4.  **Evaluasi Robustness**: 
    *   Kategorikan alternatif yang tetap konsisten berada di peringkat atas di semua skenario sebagai **"Robust" (Sangat Direkomendasikan)**.
    *   Kategorikan alternatif yang peringkatnya fluktuatif secara ekstrem sebagai **"Sensitive" (Bergantung pada Kebijakan)**.
    *   Sebutkan ID Alternatif spesifik yang masuk dalam kategori Robust berdasarkan hasil log.

---

## Slide 10: Referensi Ilmiah (Academic Foundation)
Untuk memperkuat argumen, gunakan referensi berikut:
*   **Lee & Cho (2025)**: Menggunakan kerangka kerja tiga tahap (Suitability $\rightarrow$ Regulation $\rightarrow$ Allocation) untuk lokasi vertiport. [Link](https://www.mdpi.com/2673-7590/5/2/58)
*   **Jung et al. (2021)**: Membandingkan AHP dan ANP, menekankan pentingnya faktor kebisingan dan penerimaan publik. [Link](https://kiss.kstudy.com/Detail/Ar?key=3911723)
*   **Sohn et al. (2025)**: Pendekatan *Latent Factor Analysis* untuk menyeimbangkan antara *Suitability* (kelayakan) dan *Attractiveness* (daya tarik). [Link](https://arxiv.org/html/2503.23090v1)
*   **Jin & Ma (2025)**: Integrasi transportasi darat sebagai kriteria kritis dalam pemilihan lokasi vertiport. [Link](https://www.mdpi.com/2624-6511/8/6/202)

---

## Slide 11: Kesimpulan & Rekomendasi
*   Sebutkan lokasi final yang direkomendasikan.
*   Saran untuk pengembangan selanjutnya (misal: menambah data hazard banjir asli atau mempertimbangkan aspek ekonomi lahan).
