from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)
client = MongoClient('mongodb://localhost:27017/')
db = client['akademik']

@app.route('/')
def index():
    return render_template('index.html', 
                           mahasiswa=list(db.mahasiswa.find()),
                           dosen=list(db.dosen.find()),
                           matakuliah=list(db.matakuliah.find()),
                           kelas=list(db.kelas.find()),
                           jadwal=list(db.jadwal.find()))

# ================= MAHASISWA =================
@app.route('/tambah_mhs', methods=['POST'])
def tambah_mhs():
    db.mahasiswa.insert_one({
        'nim_mhs': request.form.get('nim_mhs'), 'nama_mhs': request.form.get('nama_mhs'),
        'jurusan': request.form.get('jurusan'), 'status': request.form.get('status'), 'no_telp': request.form.get('no_telp')
    })
    return redirect(url_for('index'))

@app.route('/hapus_mhs/<id>')
def hapus_mhs(id):
    db.mahasiswa.delete_one({'_id': ObjectId(id)})
    return redirect(url_for('index'))

@app.route('/update_mhs/<id>', methods=['POST'])
def update_mhs(id):
    db.mahasiswa.update_one({'_id': ObjectId(id)}, {'$set': {'nama_mhs': request.form.get('nama_mhs')}})
    return redirect(url_for('index'))

# ================= DOSEN =================
@app.route('/tambah_dosen', methods=['POST'])
def tambah_dosen():
    db.dosen.insert_one({
        'nidn': request.form.get('nidn'), 'nama_dosen': request.form.get('nama_dosen'), 'kode_dosen': request.form.get('kode_dosen')
    })
    return redirect(url_for('index'))

@app.route('/hapus_dosen/<id>')
def hapus_dosen(id):
    db.dosen.delete_one({'_id': ObjectId(id)})
    return redirect(url_for('index'))

# ================= MATAKULIAH =================
@app.route('/tambah_mk', methods=['POST'])
def tambah_mk():
    db.matakuliah.insert_one({
        'kode_mk': request.form.get('kode_mk'), 'nama_mk': request.form.get('nama_mk'), 'sks': request.form.get('sks')
    })
    return redirect(url_for('index'))

@app.route('/hapus_mk/<id>')
def hapus_mk(id):
    db.matakuliah.delete_one({'_id': ObjectId(id)})
    return redirect(url_for('index'))

# ================= KELAS =================
@app.route('/tambah_kelas', methods=['POST'])
def tambah_kelas():
    db.kelas.insert_one({'id_kelas': request.form.get('id_kelas'), 'ruangan': request.form.get('ruangan')})
    return redirect(url_for('index'))

@app.route('/hapus_kelas/<id>')
def hapus_kelas(id):
    db.kelas.delete_one({'_id': ObjectId(id)})
    return redirect(url_for('index'))

# ================= JADWAL (TERHUBUNG) =================
@app.route('/tambah_jadwal', methods=['POST'])
def tambah_jadwal():
    kode_mk = request.form.get('kode_mk')
    # Mengambil nama_mk dari collection matakuliah agar sinkron
    data_mk = db.matakuliah.find_one({'kode_mk': kode_mk})
    nama_mk = data_mk['nama_mk'] if data_mk else '-'

    db.jadwal.insert_one({
        'id_jadwal': request.form.get('id_jadwal'),
        'nama_mk': nama_mk,
        'kode_mk': kode_mk,
        'kode_dosen': request.form.get('kode_dosen'),
        'no_ruang': request.form.get('no_ruang'),
        'hari': request.form.get('hari'),
        'jam': request.form.get('jam'),
        'kel_praktek': request.form.get('kel_praktek', '-'),
        'kode_gabung': request.form.get('kode_gabung', '-')
    })
    return redirect(url_for('index'))

@app.route('/hapus_jadwal/<id>')
def hapus_jadwal(id):
    db.jadwal.delete_one({'_id': ObjectId(id)})
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)