from flask import Flask, render_template, request, jsonify, abort

app = Flask(__name__)

PROFILE = {
    "nama": "Refy Fadlurohman, S.Kom",
    "panggilan": "Refy",
    "tagline": "UI/UX Designer & Data Analyst",
    "about": (
        "Sarjana Sistem Informasi UNIKU yang suka menerjemahkan logika sistem "
        "yang rumit menjadi antarmuka yang intuitif. Terbiasa memecahkan masalah "
        "secara analitis, cepat beradaptasi dengan tim, dan menjelaskan ide teknis "
        "dengan lugas."
    ),
    "email": "fadlurohmanrefy.0@gmail.com",
    "wa": "6285793679865",
    "ig": "fadlurohman.0",
}

SKILLS = [
    {"judul": "UI/UX Design", "isi": "Wireframing dan prototyping interaktif di Figma & Framer."},
    {"judul": "System Testing", "isi": "Black Box Testing dan perhitungan kompleksitas logika program."},
    {"judul": "Data Analysis", "isi": "Python, Pandas, SQL, dan model klasifikasi teks."},
    {"judul": "Tools", "isi": "Android Studio, Java, Kotlin, Adobe Audition."},
]

# Teks detail di bawah disusun dari slide portofolio dan screenshot kamu.
# Silakan edit supaya sesuai kenyataan (terutama bagian "info", "stats", "fitur").
PROJECTS = [
    {
        "slug": "quik-wash-laundry",
        "no": "01",
        "judul": "Quik & Wash Laundry",
        "ringkas": "Digitalisasi usaha laundry nyata: sistem pencatatan berbasis web dengan dasbor admin dan laporan keuangan otomatis.",
        "tags": ["Web", "UI/UX", "Dashboard"],
        "cover": "img/laporan_keuangan.png",
        "imgs": [
            {"f": "img/manajemen_layanan.png", "c": "Manajemen layanan"},
            {"f": "img/pesanan_baru.png", "c": "Form pesanan baru"},
            {"f": "img/laporan_keuangan.png", "c": "Laporan keuangan"},
            {"f": "img/alur.png", "c": "Alur sistem (user flow)"},
        ],
        "info": [
        ("Jenis", "Proyek kerja praktik (tim 5 orang)"),
        ("Konteks", "Digitalisasi UMKM laundry yang beroperasi nyata"),
        ("Peran", "Pengembang sistem dan QA testing"),
        ("Fokus", "UI/UX, alur pengguna, pelaporan keuangan"),
        ("Keluaran", "Laporan keuangan yang dapat diekspor ke PDF"),],
        "stats": [("5", "Anggota tim"), ("Nyata", "Usaha laundry sungguhan"), ("PDF", "Ekspor laporan")],
        "overview": (
            "Proyek kerja praktik bersama tim beranggotakan 5 orang untuk membantu digitalisasi "
            "sebuah usaha laundry yang beroperasi nyata. Sistem web ini menggantikan pencatatan "
            "manual dengan alur yang terstruktur dan transparan. Peran saya meliputi ikut "
            "membangun sistem serta menjadi penguji (QA testing)."
        ),
        "fitur": [
            "Dasbor admin dan halaman pelanggan dengan alur pengguna yang sederhana.",
            "Manajemen layanan (Cuci & Lipat, Cuci & Setrika, Dry Cleaning).",
            "Form pembuatan pesanan baru (nama, nomor telepon/WhatsApp, alamat).",
            "Laporan keuangan dengan filter periode, jenis, dan status.",
            "Ringkasan total pendapatan, transaksi sukses, dan transaksi dibatalkan.",
            "Rekapitulasi laporan otomatis yang bisa diekspor ke PDF.",
            "Pengujian sistem (QA) menggunakan Black Box Testing sebelum sistem digunakan.",
        ],
        "tantangan": "Pengelolaan data transaksi manual yang rentan terhadap kesalahan pencatatan dan lambatnya pelaporan keuangan kepada pemilik usaha.",
        "solusi": "Membangun sistem pencatatan berbasis web yang terstruktur dengan alur pengguna (user flow) yang sederhana dan transparan.",
        "hasil": "Operasional laundry menjadi lebih efisien, transparan, dan meminimalisir kesalahan rekapitulasi data keuangan, sehingga usaha mikro ini terbantu beralih dari pencatatan manual ke sistem digital.",
    },
    {
        "slug": "uniku-bridge",
        "no": "02",
        "judul": "UNIKU Bridge",
        "ringkas": "Platform magang untuk mahasiswa UNIKU: cari lowongan dan pantau status lamaran lewat timeline.",
        "tags": ["Figma", "UI/UX", "Prototype"],
        "cover": "img/lacak_lamaran.png",
        "imgs": [
            {"f": "img/lowongan.png", "c": "Pencarian lowongan magang"},
            {"f": "img/lacak_lamaran.png", "c": "Timeline status lamaran"},
        ],
        "info": [
        ("Jenis", "Proyek mata kuliah akhir (individu)"),
        ("Peran", "Perancang UI/UX, dikerjakan sendiri"),
        ("Fokus", "Navigasi pencarian dan visualisasi status lamaran"),
        ("Pengguna", "Mahasiswa UNIKU dan institusi"),],
        "stats": [("1", "Dikerjakan sendiri"), ("Real-time", "Pelacakan status"), ("Timeline", "Visual vertikal")],
        "overview": (
            "Antarmuka halaman pencarian tempat kerja praktik/magang yang ramah pengguna, "
            "dilengkapi fitur timeline untuk melacak status lamaran secara real-time."
        ),
        "fitur": [
            "Kolom pencarian posisi magang (contoh: UI Designer).",
            "Kartu lowongan berisi posisi, perusahaan, jurusan, dan durasi.",
            "Tombol Lihat Detail untuk informasi lowongan.",
            "Timeline vertikal untuk memantau tahap seleksi berkas dan wawancara.",
        ],
        "tantangan": "Mahasiswa sering kesulitan mencari informasi lowongan magang yang terkurasi dan kesulitan memantau sejauh mana proses seleksi berkas mereka berjalan.",
        "solusi": "Merancang alur navigasi pencarian yang cepat serta fitur visualisasi status lamaran berbentuk timeline vertikal yang informatif.",
        "hasil": "Konsep produk digital yang solutif untuk menjembatani kebutuhan mahasiswa dan institusi dalam mencari tempat magang berkualitas.",
    },
        {
        "slug": "analisis-sentimen-cnn-bilstm",
        "no": "03",
        "judul": "Sentimen Aksi Kamisan (CNN-BiLSTM)",
        "ringkas": "Skripsi: klasifikasi sentimen 4.938 cuitan di X tentang Aksi Kamisan dan penegakan HAM dengan model hybrid CNN-BiLSTM.",
        "tags": ["Python", "Deep Learning", "NLP"],
        "cover": "img/model_hybrid.png",
        "imgs": [
            {"f": "img/model_hybrid.png", "c": "Arsitektur model hybrid CNN-BiLSTM"},
            {"f": "img/dashboard.png", "c": "Aplikasi analisis sentimen (Streamlit)"},
        ],
        "info": [
            ("Jenis", "Skripsi S1 (dikerjakan sendiri)"),
            ("Judul", "Implementasi Hybrid Deep Learning (CNN-BiLSTM) untuk Analisis Sentimen Isu Aksi Kamisan terhadap Penegakan HAM di Media Sosial X"),
            ("Data", "4.938 cuitan, dikumpulkan lewat crawling (5 Nov 2024 - 17 Apr 2026), dilabeli manual"),
            ("Teknik", "Word2Vec, SMOTE, CNN + BiLSTM"),
            ("Antarmuka", "Streamlit"),
        ],
        "stats": [("4.938", "Cuitan dianalisis"), ("70%", "Akurasi pada data uji"), ("3", "Kelas sentimen")],
        "overview": (
            "Skripsi S1 yang saya kerjakan sendiri. Saya mengumpulkan dan melabeli cuitan di media sosial X "
            "tentang gerakan Aksi Kamisan, lalu mengimplementasikan model Hybrid Deep Learning CNN-BiLSTM "
            "untuk mengklasifikasikan sentimen publik menjadi positif, negatif, dan netral. Model dibungkus "
            "dalam aplikasi Streamlit: pengguna memasukkan teks, lalu sistem menampilkan sentimen, tingkat "
            "keyakinan, dan tahap prapemrosesannya."
        ),
        "fitur": [
            "Pengumpulan data lewat crawling, penyaringan data ganda, dan pelabelan manual tiga kelas oleh peneliti.",
            "Prapemrosesan teks: pembersihan, penyeragaman huruf, normalisasi kata gaul, penghapusan kata hubung, dan stemming.",
            "Representasi teks dengan Word2Vec dan penyeimbangan kelas minoritas dengan SMOTE.",
            "CNN untuk mengekstraksi fitur lokal dan BiLSTM untuk menangkap konteks kalimat dua arah.",
            "Pelatihan 10 epoch, batch size 64, pembagian data 80:20, evaluasi dengan Confusion Matrix, precision, recall, dan F1-score.",
            "Aplikasi demo Streamlit yang menampilkan hasil dan tahap prapemrosesan teks.",
        ],
        "tantangan": "Teks opini di media sosial X tidak terstruktur: banyak bahasa gaul, singkatan, dan sarkasme. Kelas negatif juga sangat sedikit (5,5%), sehingga data tidak seimbang.",
        "solusi": "Menyusun alur prapemrosesan lima tahap, merepresentasikan teks dengan Word2Vec, menyeimbangkan kelas dengan SMOTE, lalu melatih model hybrid CNN-BiLSTM.",
        "hasil": (
            "Akurasi 70% pada 1.505 data uji. Setelah SMOTE, kelas negatif mencapai recall 71% dan F1-score 69%. "
            "Sentimen publik didominasi positif (50,8%) dan netral (43,7%), sedangkan negatif 5,5%, "
            "menunjukkan dukungan digital yang kuat terhadap Aksi Kamisan. Skripsi ini juga mencatat keterbatasan "
            "(overfitting setelah epoch awal) dan merekomendasikan early stopping serta hyperparameter tuning."
        ),
    },
]

EXPERIENCE = [
    {
        "th": "Jul - Agu 2025",
        "tipe": "KKN",
        "peran": "Ketua Kelompok KKN",
        "tempat": "Universitas Kuningan · Desa Ciledug Lor, Kab. Cirebon",
        "poin": [
            "Memimpin tim KKN beranggotakan 21 orang merancang dan menjalankan program pemberdayaan masyarakat lintas sektor.",
            "Mendampingi UMKM: pengurusan legalitas (NIB), perancangan logo dan kemasan, serta penyuluhan digital marketing.",
            "Mengenalkan literasi digital kepada siswa SD dan madrasah, memilah sampah organik dan non-organik, serta membuat eco-enzyme bersama warga.",
        ],
    },
    {
        "th": "Nov - Des 2024",
        "tipe": "Pemilu",
        "peran": "Anggota KPPS, Pilkada 2024",
        "tempat": "KPU Kabupaten Kuningan",
        "poin": [
            "Mengelola logistik, verifikasi daftar pemilih tetap, dan administrasi surat suara di tingkat TPS.",
            "Menyusun rekapitulasi formulir hasil pemungutan suara dengan ketelitian tinggi.",
        ],
    },
    {
        "th": "Jan - Feb 2024",
        "tipe": "Pemilu",
        "peran": "Anggota KPPS, Pemilu 2024 (Pilpres dan Pileg)",
        "tempat": "KPU Kabupaten Kuningan",
        "poin": [
            "Menyelenggarakan pemungutan dan perhitungan suara secara transparan dan akurat.",
            "Mengatur alur pemilih di TPS dan melayani administrasi pendaftaran sesuai standar operasional KPU.",
        ],
    },
    {
        "th": "2026",
        "tipe": "Kerja Praktik",
        "peran": "Pengembang Sistem & QA Testing, Quik & Wash Laundry",
        "tempat": "Proyek kerja praktik, tim 5 orang",
        "poin": [
            "Ikut membangun sistem pencatatan berbasis web untuk membantu digitalisasi usaha laundry yang beroperasi nyata.",
            "Menjadi penguji sistem (QA testing) dan merancang antarmuka dasbor admin serta pelanggan.",
            "Menyediakan fitur rekapitulasi laporan keuangan otomatis yang dapat diekspor ke PDF.",
        ],
    },
    {
        "th": "2022 - 2024",
        "tipe": "Organisasi",
        "peran": "Ketua Divisi Keagamaan, Olahraga dan Sosial",
        "tempat": "Himpunan Mahasiswa Sistem Informasi (HMSI)",
        "poin": [
            "Merancang dan mengorganisir program kerja divisi bersama anggota.",
            "Bertanggung jawab atas pertandingan persahabatan (fun match) internal dan eksternal mahasiswa Sistem Informasi.",
        ],
    },
    {
        "th": "2019 - 2025",
        "tipe": "Organisasi",
        "peran": "Sekretaris",
        "tempat": "Pemuda Pemudi Dusun Manis",
        "poin": [
            "Mencatat dan melaporkan proposal serta surat menyurat secara transparan dan akurat.",
            "Menyusun dan menyampaikan laporan pertanggungjawaban kepada tokoh dan masyarakat dusun.",
        ],
    },
    {
        "th": "17 Agu 2023",
        "tipe": "Kepanitiaan",
        "peran": "Ketua Pelaksana, PHBN 17 Agustus",
        "tempat": "Kepanitiaan peringatan hari besar nasional",
        "poin": [
            "Menyusun rencana dan jadwal acara, membentuk struktur panitia, dan membagi tugas sesuai kemampuan anggota.",
            "Berkoordinasi dengan panitia, pemerintah daerah, institusi pendidikan, dan sponsor.",
            "Mengawasi pelaksanaan, lalu menyusun laporan kegiatan dan keuangan serta memimpin rapat evaluasi.",
        ],
    },
    {
        "th": "2022",
        "tipe": "Kepanitiaan",
        "peran": "Penanggung Jawab, Lomba PES Sistem Informasi Festival",
        "tempat": "Himpunan Mahasiswa Sistem Informasi",
        "poin": [
            "Merancang dan melaksanakan lomba yang diikuti seluruh mahasiswa Program Studi Sistem Informasi.",
        ],
    },
    {
        "th": "2022",
        "tipe": "Kepanitiaan",
        "peran": "Mentor, Study Club",
        "tempat": "Himpunan Mahasiswa Sistem Informasi",
        "poin": [
            "Membimbing mahasiswa mengembangkan keterampilan kepemimpinan dan organisasi, serta memberi umpan balik yang membangun.",
        ],
    },
        {
        "th": "Sidang 18 Jun 2026",
        "tipe": "Skripsi",
        "peran": "Peneliti, Analisis Sentimen Aksi Kamisan dengan CNN-BiLSTM",
        "tempat": "Universitas Kuningan (UNIKU)",
        "poin": [
            "Mengumpulkan dan melabeli 4.938 cuitan di X, lalu membangun alur prapemrosesan, Word2Vec, dan SMOTE.",
            "Melatih dan mengevaluasi model hybrid CNN-BiLSTM dengan akurasi 70% pada 1.505 data uji.",
            "Membangun aplikasi demo berbasis Streamlit untuk menampilkan hasil klasifikasi.",
        ],
    },
    {
        "th": "2022 - 2026",
        "tipe": "Pendidikan",
        "peran": "S1 Sistem Informasi, IPK 3.75",
        "tempat": "Universitas Kuningan (UNIKU)",
        "poin": [
            "Fokus: rekayasa perangkat lunak, analisis sistem, UI/UX, dan pengolahan data dengan Python.",
        ],
    },
]

CERTS = [
    {"nama": "Information Technology Specialist: HTML and CSS", "dari": "Certiport", "masa": "Agu 2025 - Agu 2030"},
    {"nama": "12+ Essential Skills: Emotional Intelligence", "dari": "GNIK", "masa": "Jul 2026 - Jul 2027"},
    {"nama": "12+ Essential Skills: Adaptability", "dari": "GNIK", "masa": "Jul 2026 - Jul 2027"},
    {"nama": "12+ Essential Skills: Social Influence", "dari": "GNIK", "masa": "Jul 2026 - Jul 2027"},
    {"nama": "12+ Essential Skills: Self Efficacy", "dari": "GNIK", "masa": "Jul 2026 - Jul 2027"},
    {"nama": "12+ Essential Skills: Digital Literacy", "dari": "GNIK", "masa": "Jul 2026 - Jul 2027"},
]


@app.route("/")
def home():
    return render_template("index.html", p=PROFILE, skills=SKILLS,
                           projects=PROJECTS, experience=EXPERIENCE, certs=CERTS)


@app.route("/proyek/<slug>")
def proyek(slug):
    idx = next((i for i, x in enumerate(PROJECTS) if x["slug"] == slug), None)
    if idx is None:
        abort(404)
    prev_p = PROJECTS[idx - 1] if idx > 0 else None
    next_p = PROJECTS[idx + 1] if idx < len(PROJECTS) - 1 else None
    return render_template("proyek.html", p=PROFILE, pr=PROJECTS[idx],
                           prev_p=prev_p, next_p=next_p)


import os
import re
import pickle
import numpy as np
from flask import Flask, render_template, request, jsonify, abort
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory

SKRIPSI_DIR = r"C:\Users\MyLaptop\Documents\Perkuliahan\SINFC-2022-03\Skripsi\Judul ACC\Dashboard_Skripsi_Refy"
MODEL_PATH = os.path.join(SKRIPSI_DIR, "model_hybrid_kamisan.h5")
TOKENIZER_PATH = os.path.join(SKRIPSI_DIR, "tokenizer_kamisan.pickle")

LABELS = ["Negatif", "Netral", "Positif"]

model = load_model(MODEL_PATH, compile=False)
with open(TOKENIZER_PATH, "rb") as handle:
    tokenizer = pickle.load(handle)
stemmer = StemmerFactory().create_stemmer()

slang_dict = {
    "yg": "yang", "ga": "tidak", "gak": "tidak", "enggak": "tidak", "g": "tidak",
    "kalo": "kalau", "kl": "kalau", "klo": "kalau", "dgn": "dengan", "dr": "dari",
    "bgt": "banget", "bener": "benar", "udah": "sudah", "udh": "sudah", "sdh": "sudah",
    "gw": "saya", "gue": "saya", "gua": "saya", "lu": "kamu", "lo": "kamu",
    "gpp": "tidak apa apa", "gapapa": "tidak apa apa", "ajg": "anjing", "bgst": "bangsat",
    "wowok": "prabowo", "wowo": "prabowo", "mulyono": "jokowi", "wiwi": "jokowi",
    "krn": "karena", "tp": "tapi", "tpi": "tapi", "trs": "terus", "jd": "jadi",
    "utk": "untuk", "cmn": "cuma", "pd": "pada", "jg": "juga", "sm": "sama",
    "hr": "hari", "rame": "ramai"
}


def preprocess_text(text: str) -> str:
    text = str(text).lower()
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    text = re.sub(r'\@\w+|\#', '', text)
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    words = text.split()
    normalized_words = [slang_dict.get(word, word) for word in words]
    text = ' '.join(normalized_words)
    text = stemmer.stem(text)
    return text


@app.post("/predict")
def predict():
    teks = ((request.get_json(silent=True) or {}).get("text") or "").strip()
    if not teks:
        return jsonify(error="Teks kosong."), 400

    cleaned_text = preprocess_text(teks)
    seq = tokenizer.texts_to_sequences([cleaned_text])
    padded = pad_sequences(seq, maxlen=50, padding='post')

    prediction = model.predict(padded, verbose=0)
    class_idx = int(np.argmax(prediction[0]))
    label = LABELS[class_idx]
    confidence = round(float(prediction[0][class_idx]) * 100, 2)

    return jsonify(
        label=label,
        confidence=confidence,
        cleaned_text=cleaned_text,
    )


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)