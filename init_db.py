import sqlite3

def init_database():
    conn = sqlite3.connect('rs_antrean.db')
    cursor = conn.cursor()

    # Tabel Poli [cite: 125]
    cursor.execute('''CREATE TABLE IF NOT EXISTS poli (
                        id_poli INTEGER PRIMARY KEY AUTOINCREMENT,
                        nama_poli TEXT NOT NULL)''')

    # Tabel Antrean [cite: 128]
    cursor.execute('''CREATE TABLE IF NOT EXISTS antrean (
                        id_antrean INTEGER PRIMARY KEY AUTOINCREMENT,
                        nama_pasien TEXT NOT NULL,
                        id_poli INTEGER,
                        nomor_urut INTEGER,
                        status TEXT DEFAULT 'Menunggu',
                        FOREIGN KEY(id_poli) REFERENCES poli(id_poli))''')

    # Data Dummy Poli [cite: 36, 125]
    cursor.executemany("INSERT OR IGNORE INTO poli (id_poli, nama_poli) VALUES (?, ?)", 
                       [(1, 'Poli Umum'), (2, 'Poli Penyakit Dalam'), (3, 'Poli Jantung')])
    
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_database()