Cara Menjalankan Aplikasi
Aplikasi ini dikembangkan menggunakan bahasa pemrograman Python dengan framework Flask dan terhubung ke database Microsoft SQL Server melalui library pyodbc. Sebelum menjalankan aplikasi, pastikan Python telah terpasang pada komputer yang digunakan. Seluruh library yang dibutuhkan oleh aplikasi telah dicantumkan pada file requirements.txt. Untuk menginstal seluruh dependency secara otomatis, buka terminal atau command prompt pada direktori proyek, kemudian jalankan perintah berikut: 

pip install -r requirement.txt

Perintah tersebut akan membaca daftar library yang terdapat pada file requirements.txt dan menginstalnya secara otomatis. Dengan demikian, pengguna tidak perlu menginstal setiap library secara manual. Setelah seluruh dependency berhasil terinstal, lakukan penyesuaian konfigurasi database pada file app.py, khususnya pada variabel SERVER dan DATABASE, agar sesuai dengan konfigurasi Microsoft SQL Server yang digunakan. Setelah konfigurasi 
selesai, aplikasi dapat dijalankan dengan perintah: 

python Tugas7.py

Jika proses berjalan dengan baik, Flask akan menjalankan web server lokal dan menampilkan alamat yang dapat diakses melalui browser. Secara bawaan, aplikasi dapat dibuka melalui alamat yang muncul pada terminal.
File requirements.txt digunakan untuk menyimpan daftar library Python yang dibutuhkan oleh aplikasi. Keberadaan file ini memudahkan pengguna lain dalam menyiapkan lingkungan kerja yang sama tanpa harus mengetahui satu per satu library yang digunakan selama pengembangan.

Pada proyek ini, file requirements.txt berisi dependency utama yang diperlukan untuk menjalankan aplikasi, yaitu Flask sebagai framework web dan pyodbc sebagai penghubung antara aplikasi Python dan database Microsoft SQL Server. Dengan menggunakan perintah pip install -r requirements.txt, seluruh dependency tersebut dapat diinstal secara otomatis sehingga aplikasi dapat dijalankan dengan lebih mudah dan konsisten pada perangkat yang berbeda.
