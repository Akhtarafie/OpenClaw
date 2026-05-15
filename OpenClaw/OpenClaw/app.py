from flask import Flask, render_template, request
from model import rekomendasi, movie_matrix  # Pastikan mengimport movie_matrix juga

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    # Ambil daftar judul film dari index matrix untuk isi dropdown Select2
    # .index.tolist() penting supaya jadi list nama film biasa
    film_list = sorted(movie_matrix.index.tolist())
    
    hasil = []
    judul_pilihan = None

    if request.method == 'POST':
        judul_pilihan = request.form.get('film')
        if judul_pilihan:
            # Panggil fungsi rekomendasi dari model.py
            hasil = rekomendasi(judul_pilihan)

    return render_template('index.html', film_list=film_list, hasil=hasil)

if __name__ == '__main__':
    app.run(debug=True)