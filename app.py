from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

# Fungsi Diagnosis Awal (Rule-Based) [cite: 132, 133]
def rekomendasi_poli(gejala):
    gejala = gejala.lower()
    if "jantung" in gejala or "nyeri dada" in gejala:
        return 3  # ID Poli Jantung
    elif "demam" in gejala or "batuk" in gejala:
        return 2  # ID Poli Penyakit Dalam
    else:
        return 1  # ID Poli Umum

# Menghubungkan ke Database [cite: 81, 84]
def get_db():
    conn = sqlite3.connect('rs_antrean.db')
    conn.row_factory = sqlite3.Row
    return conn

# Rute 1: Menampilkan Halaman Utama [cite: 74]
@app.route('/')
def home():
    return render_template('index.html')

# Rute 2: Memproses Pendaftaran Pasien [cite: 109, 110]
@app.route('/daftar_antrean', methods=['POST'])
def daftar():
    data = request.json
    nama = data.get('nama')
    gejala = data.get('gejala')
    
    id_poli_tujuan = rekomendasi_poli(gejala)
    
    conn = get_db()
    cur = conn.cursor()
    
    # Hitung nomor antrean terbaru untuk poli tersebut [cite: 119]
    cur.execute('SELECT COUNT(*) FROM antrean WHERE id_poli = ?', (id_poli_tujuan,))
    nomor_baru = cur.fetchone()[0] + 1
    
    # Simpan ke database [cite: 121, 128]
    cur.execute('INSERT INTO antrean (nama_pasien, id_poli, nomor_urut) VALUES (?, ?, ?)',
                 (nama, id_poli_tujuan, nomor_baru))
    conn.commit()
    
    # Ambil nama poli untuk jawaban ke user
    cur.execute('SELECT nama_poli FROM poli WHERE id_poli = ?', (id_poli_tujuan,))
    nama_poli = cur.fetchone()[0]
    conn.close()
    
    return jsonify({
        "status": "Sukses",
        "nama": nama,
        "nomor_antrean": nomor_baru,
        "rekomendasi_poli": nama_poli
    })

if __name__ == '__main__':
    app.run(debug=True)