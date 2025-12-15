data_panen = {
    'lokasi 1': {
        'nama_lokasi':'Kebun A',
        'hasil_panen': {
            'padi': 1200,
            'jagung': 800,
            'kedelai': 500
        }
    },

    'lokasi 2': {
        'nama_lokasi':'Kebun B',
        'hasil_panen': {
            'padi': 1500,
            'jagung': 900,
            'kedelai': 450
        }
    },

    'lokasi 3': {
        'nama_lokasi':'Kebun C',
        'hasil_panen':{
            'padi': 1100,
            'jagung': 750,
            'kedelai': 600,
        }
    },

    'lokasi 4': {
        'nama_lokasi':'Kebun C',
        'hasil_panen':{
            'padi': 1300,
            'jagung': 850,
            'kedelai': 550,
        }
    },
    'lokasi 5': {
        'nama_lokasi':'Kebun C',
        'hasil_panen':{
            'padi': 1400,
            'jagung': 950,
            'kedelai': 480,
        }
    },
}
print("Soal no.1 Menampilkan semua data hasil panen serta detail lokasinya")

for key, lokasi in data_panen.items():
    print(f"Nomor Lokasi : {key}")
    print(f"Nama : {lokasi['nama_lokasi']}")
    print("Hasil Panen:")
    for tanaman, jumlah in lokasi['hasil_panen'].items():
        print(f" - {tanaman} : {jumlah}")
    print("")


print("Soal no.2 Menampilkan jumlah hasil panen jagung dari lokasi 2")

jagung_lokasi2 = data_panen['lokasi 2']['hasil_panen']['jagung']
print ("hasil panen jagung dari lokasi 2 adalah :",jagung_lokasi2)
print("")

print("Soal no.3 Menampilkan nama lokasi dari lokasi 3")

lokasi3 = data_panen['lokasi 3']['nama_lokasi']
print ("Nama lokasi 3 adalah", lokasi3)
print("")

print("Soal no.4 Masukkan Jumlah Hasil Panen Padi dan Kedelai Setiap Lokasi ke Dalam Variabel yang Berbeda")

Hpanen_padi = {}
Hpanen_kedelai = {}

for key, lokasi in data_panen.items():
    Hpanen_padi [key] = lokasi['hasil_panen']['padi']
    Hpanen_kedelai [key] = lokasi['hasil_panen']['kedelai']
print("Hasil panen padi adalah",Hpanen_padi )
print("Hasil panen kedelai adalah",Hpanen_kedelai )
print("")

print("Soal no.5 Buat variabel terpisah untuk menyimpan jumlah hasil panen padi dan kedelai dari setiap lokasi")

for key, lokasi in data_panen.items():
    data_padi = lokasi ['hasil_panen']['padi'] 
    data_kedelai = lokasi ['hasil_panen']['kedelai'] 
    print(key,"Padi:",data_padi,"dan kedelai:",data_kedelai)
    print()

print("Soal no.6 Membuat percabangan hasil panen")

for key, lokasi in data_panen.items():
    padi = lokasi['hasil_panen']['padi']
    jagung = lokasi['hasil_panen']['jagung']

    if padi > 1300 or jagung > 800:
        status = "Perlu Perhatian Khusus"
    else:
        status = "Kondisi Baik"

    print(f"Status untuk {key} : {status}")