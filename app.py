from flask import Flask, send_file
import os
app = Flask(__name__)

def cari_file(nama_file):
    base = os.path.dirname(os.path.abspath(__file__))
    kemungkinan = [
        os.path.join(base, "static", nama_file),
        os.path.join(base, nama_file),
        os.path.join(os.getcwd(), "static", nama_file),
        os.path.join(os.getcwd(), nama_file),
    ]
    for path in kemungkinan:
        if os.path.exists(path):
            return path
    return None

@app.route("/img/skin47")
def img_skin():
    p = cari_file("skin47.jpg")
    if p: return send_file(p)
    return "File skin47.jpg belum ketemu!", 404

@app.route("/img/hood")
def img_hood():
    p = cari_file("hood.jpg")
    if p: return send_file(p)
    return "File hood.jpg belum ketemu! Pastiin udah ditaro di static/hood.jpg", 404

@app.route("/")
def home():
    return """
    <html>
    <head>
    <title>JEFFERSON  - Official</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
    *{margin:0;padding:0;box-sizing:border-box;font-family:sans-serif}
    body{background:#08080f;color:white;padding-bottom:50px}
    .header{background:linear-gradient(180deg,#6a00ff,#1a00ff);padding:35px 20px 25px;text-align:center;border-radius:0 0 35px 35px}
    .logo{width:100px;height:100px;background:white;color:#6a00ff;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:45px;font-weight:900;margin:0 auto;border:4px solid #00ff96}
    .header h1{font-size:34px;letter-spacing:3px;margin-top:12px}
    .header p{font-size:12px;opacity:0.85;margin-top:5px;line-height:1.5}
    .badge{background:#00ff96;color:black;display:inline-block;padding:6px 14px;border-radius:20px;font-size:12px;font-weight:bold;margin-top:12px}
    .menu{display:flex;gap:10px;justify-content:center;padding:15px;flex-wrap:wrap}
    .menu a{background:#1a1a2e;color:white;padding:11px 18px;border-radius:20px;text-decoration:none;font-size:14px;border:1px solid #333}
    .menu a.active{background:white;color:black;font-weight:bold}
    .wrap{max-width:500px;margin:0 auto;padding:0 15px}
    .judul{font-size:18px;margin:20px 0 12px;font-weight:bold}
    .card{background:#151525;border-radius:20px;border:1px solid #2a2a45;margin-bottom:15px;padding:18px}
    .card h3{font-size:17px;margin-top:8px}
    .card p{font-size:13px;color:#aaa;margin:8px 0;line-height:1.5}
    .tag{display:inline-block;background:#6a00ff;padding:5px 11px;border-radius:10px;font-size:11px;font-weight:bold}
    .btn{display:block;text-align:center;padding:14px;border-radius:15px;text-decoration:none;font-weight:bold;font-size:14px;margin-top:12px}
    .btn-dc{background:#5865F2;color:white}
    .btn-wa{background:#25D366;color:white}
    .btn-putih{background:white;color:black}
    .member{display:flex;align-items:center;gap:12px;background:#151525;padding:12px;border-radius:18px;margin-bottom:10px;border:1px solid #2a2a45}
    .avatar{width:50px;height:50px;border-radius:50%;background:#6a00ff;display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:bold}
    .member b{font-size:14px}
    .member span{font-size:12px;color:#00ff96}
    .footer{text-align:center;color:#555;font-size:12px;margin-top:30px;line-height:1.6}
    </style>
    </head>
    <body>
        <div class="header">
            <div class="logo">J</div>
            <h1>JEFFERSON</h1>
            <p>Ontop selalu- Pmc xzy. Tai tai apa yang ada bannya?<br>SOLID - LOYAL - Aristo gembrot</p>
            <div class="badge">ALL CC NGA NGANGKAT</div>
        </div>
        <div class="menu">
            <a href="/" class="active">Home</a>
            <a href="/story">Story</a>
            <a href="/idskin">ID Skin</a>
            <a href="/hood">Hood</a>
        </div>
        <div class="wrap">
            <a class="btn btn-dc" href="https://discord.gg/7bMUcQrZK">JOIN DISCORD JEFFERSON</a>
            <a class="btn btn-wa" href="https://chat.whatsapp.com/Bm1Fg39pmgWDoUMNGGR24T?s=cl&p=a&iam=2">JOIN GRUP WHATSAPP</a>
            <div class="judul">Story </div>
            <div class="card">
                <span class="tag">STORY </span>
                <h3>STORYLINE JEFFERSON</h3>
                <p>Story Jefferson.</p>
                <a class="btn btn-putih" href="/story">BACA STORYLINE LENGKAP</a>
            </div>
            <div class="judul">ID Skin Member</div>
            <div class="card">
                <span class="tag" style="background:#ff2d55">ID SKIN</span>
                <h3>Skin ID 47 - Jefferson Official</h3>
                <p>Id Skin jefferson.</p>
                <a class="btn btn-putih" href="/idskin">LIAT ID SKIN</a>
            </div>
            <div class="judul">Hood Location </div>
            <div class="card">
                <span class="tag" style="background:#ff9500">HOOD OFFICIAL</span>
                <h3>Hood Jefferson - Wilayah Tempur ontop</h3>
                <p>Peta wilayah hood Jefferson di Los Santos. Pencet buat liat peta lengkapnya.</p>
                <a class="btn btn-putih" href="/hood">LIAT HOOD</a>
            </div>
            <div class="judul">SESEPUH</div>
            <div class="member"><div class="avatar">J</div><div><b>Rex | Leader</b><br><span>Founder </span></div></div>
            <div class="member"><div class="avatar" style="background:#ff2d55">R</div><div><b>Ajajel | Sesepuh</b><br><span>War Leader</span></div></div>
            <div class="member"><div class="avatar" style="background:#00ff96;color:black">A</div><div><b>Ronaldo | Mega Bintang</b><br><span>Most Kill</span></div></div>
            <div class="footer">JEFFERSON GROUP - 2026<br>Kita Ontop</div>
        </div>
    </body>
    </html>
    """

@app.route("/story")
def story():
    return """
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>STORYLINE JEFFERSON</title>
    <style>body{background:#08080f;color:white;font-family:sans-serif;padding:20px 15px;padding-bottom:50px}.wrap{max-width:600px;margin:0 auto}h1{text-align:center;font-size:22px;margin-bottom:5px}.sub{text-align:center;color:#00ff96;font-size:12px;font-weight:bold;margin-bottom:25px;letter-spacing:2px}.card{background:#151525;padding:20px;border-radius:20px;border:1px solid #2a2a45}.card p{font-size:14.5px;line-height:1.8;color:#ddd;margin-bottom:15px;text-align:justify}a{color:#00ff96;text-decoration:none;font-weight:bold;display:block;text-align:center;margin-top:20px}.back{background:white;color:black;padding:14px;border-radius:15px}</style></head>
    <body><div class="wrap">
    <h1>STORYLINE JEFFERSON</h1><div class="sub">OFFICIAL STORY - JEFFERSON</div>
    <div class="card">
    <p>Jefferson didirikan di kawasan jalanan Jefferson, Los Santos, pada awal tahun 2000-an oleh sekelompok pemuda yang tumbuh di tengah kerasnya kehidupan perkotaan. Pada masa itu, lingkungan Jefferson sering menjadi tempat terjadinya intimidasi, perselisihan antarkelompok, dan perebutan pengaruh. Merasa perlu membangun persaudaraan yang dapat memberikan perlindungan serta rasa memiliki, seorang pemuda karismatik bernama Sambo mulai mengumpulkan teman-teman terdekatnya. Dari perkumpulan kecil tersebut, lahirlah sebuah kelompok yang kemudian dikenal dengan nama Jefferson.</p>
    <p>Nama Jefferson dipilih sebagai identitas yang mencerminkan kebersamaan, kehormatan, dan loyalitas terhadap sesama anggota. Bagi Sambo, Jefferson bukan sekadar nama kelompok, melainkan simbol persatuan bagi mereka yang tumbuh di lingkungan yang penuh tantangan. Dengan identitas khas dan bendera berwarna hijau sebagai lambang persaudaraan, mereka mulai membangun eksistensi di kawasan tersebut. Sejak awal, Sambo menanamkan prinsip bahwa setiap anggota harus saling menghormati, menjaga kepercayaan, dan bertanggung jawab atas nama Jefferson.</p>
    <p>Perjalanan awal Jefferson tidak berjalan dengan mudah. Kehadiran mereka mulai menarik perhatian kelompok-kelompok lama yang telah lebih dahulu memiliki pengaruh di kawasan tersebut. Perbedaan kepentingan dan perselisihan sering kali menguji kekompakan para anggota. Namun, melalui solidaritas, kedisiplinan, dan tekad yang kuat, Jefferson perlahan mendapatkan pengakuan dari masyarakat sekitar. Seiring berjalannya waktu, semakin banyak pemuda yang tertarik bergabung karena melihat kelompok tersebut sebagai tempat untuk membangun persahabatan dan menemukan keluarga baru.</p>
    <p>Dalam beberapa tahun berikutnya, Jefferson mengalami perkembangan yang cukup besar. Dari perkumpulan kecil yang dibentuk atas dasar kebersamaan, mereka mulai membangun struktur organisasi yang lebih teratur. Sambo menetapkan pembagian tanggung jawab yang jelas agar setiap anggota memahami peran dan kewajibannya. Loyalitas tidak hanya dinilai dari lamanya seseorang bergabung, tetapi juga dari sikap, kedisiplinan, dan kontribusinya terhadap kelompok. Sistem tersebut membantu Jefferson mempertahankan identitas serta memperkuat hubungan antaranggota.</p>
    <p>Seiring berkembangnya nama Jefferson, prinsip persaudaraan menjadi bagian penting dari kehidupan kelompok. Bendera hijau yang mereka gunakan menjadi simbol identitas dan pengingat akan sejarah terbentuknya Jefferson. Setiap anggota diharapkan menjaga nama baik kelompok, menghormati sesama, serta tidak melupakan perjuangan yang menjadi awal berdirinya mereka. Bagi Sambo, kekuatan Jefferson bukan hanya terletak pada jumlah anggotanya, melainkan pada kepercayaan dan rasa tanggung jawab yang tumbuh di antara mereka.</p>
    <p>Kini, Jefferson dikenal sebagai kelompok yang memiliki sejarah panjang dalam kehidupan jalanan Los Santos. Berawal dari perkumpulan sederhana di sudut kawasan Jefferson, mereka berkembang menjadi sebuah komunitas dengan identitas, struktur, dan prinsip yang kuat. Bagi para anggotanya, Jefferson bukan sekadar nama atau lambang pada sebuah bendera, melainkan representasi dari persaudaraan, kesetiaan, dan perjalanan hidup yang mereka lalui bersama. Selama semangat kebersamaan tetap terjaga, nama Jefferson akan terus menjadi bagian dari sejarah kawasan yang membesarkan mereka.</p>
    </div><a class="back" href="/">BALIK KE HOME</a></div></body></html>
    """

@app.route("/idskin")
def idskin():
    return """
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>ID SKIN - JEFFERSON</title>
    <style>
    body{background:#08080f;color:white;font-family:sans-serif;padding:20px 15px;padding-bottom:50px}
    .wrap{max-width:600px;margin:0 auto;text-align:center}
    h1{font-size:22px;margin-bottom:5px}
    .sub{color:#ff2d55;font-size:12px;font-weight:bold;letter-spacing:2px;margin-bottom:20px}
    .card{background:#151525;padding:18px;border-radius:20px;border:1px solid #2a2a45;margin-bottom:15px;text-align:left}
    .card img{width:100%;height:auto;display:block;border-radius:15px;border:1px solid #333;background:black}
    .card h3{font-size:18px;margin:12px 0 5px}
    .card p{font-size:13.5px;color:#aaa;line-height:1.6}
    .id-box{background:#ff2d55;color:white;display:inline-block;padding:8px 16px;border-radius:10px;font-weight:bold;font-size:14px;margin-top:10px}
    a{color:#00ff96;text-decoration:none;font-weight:bold;display:block;text-align:center;margin-top:20px}
    .back{background:white;color:black;padding:14px;border-radius:15px}
    </style></head>
    <body><div class="wrap">
    <h1>ID SKIN JEFFERSON</h1>
    <div class="sub">OFFICIAL SKIN -  JEFFERSON</div>
    <div class="card">
        <img src="/img/skin47">
        <h3>Skin ID 47</h3>
        <p><b>Nama Skin:</b> Jefferson Official<br>
        <b>ID Skin:</b> 47<br>
        <b>Pemilik:</b> Jefferson <br>
        <b>Deskripsi:</b> Credit Yizzib Gembrot.</p>
        <div class="id-box">SKINS</div>
    </div>
    <a class="back" href="/">BALIK KE HOME</a>
    </div></body></html>
    """

@app.route("/hood")
def hood():
    return """
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>HOOD - JEFFERSON</title>
    <style>
    body{background:#08080f;color:white;font-family:sans-serif;padding:20px 15px;padding-bottom:50px}
    .wrap{max-width:600px;margin:0 auto;text-align:center}
    h1{font-size:22px;margin-bottom:5px}
    .sub{color:#ff9500;font-size:12px;font-weight:bold;letter-spacing:2px;margin-bottom:20px}
    .card{background:#151525;padding:18px;border-radius:20px;border:1px solid #2a2a45;margin-bottom:15px;text-align:left}
    .card img{width:100%;height:auto;display:block;border-radius:15px;border:1px solid #333;background:black}
    .card h3{font-size:18px;margin:12px 0 5px}
    .card p{font-size:13.5px;color:#aaa;line-height:1.6}
    .id-box{background:#ff9500;color:black;display:inline-block;padding:8px 16px;border-radius:10px;font-weight:bold;font-size:14px;margin-top:10px}
    a{color:#00ff96;text-decoration:none;font-weight:bold;display:block;text-align:center;margin-top:20px}
    .back{background:white;color:black;padding:14px;border-radius:15px}
    </style></head>
    <body><div class="wrap">
    <h1>HOOD JEFFERSON</h1>
    <div class="sub">WILAYAH KEKUASAAN -  JEFFERSON</div>
    <div class="card">
        <img src="/img/hood">
        <h3>Peta Hood  - Los Santos</h3>
        <p><b>Lokasi:</b> Jefferson, Los Santos<br>
        <b>Status:</b> Wilayah Aktif Jefferson<br>
        <b>Deskripsi:</b> POS JEFFERSON.</p>
        <div class="id-box">HOOD JEFFERSON - LOS SANTOS</div>
    </div>
    <a class="back" href="/">BALIK KE HOME</a>
    </div></body></html>
    """

app.run(host="0.0.0.0", port=5000)
