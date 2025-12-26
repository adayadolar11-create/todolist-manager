Langkah 2: Membuat File .EXE (Executable)
Kita akan menggunakan PyInstaller untuk membungkus kode Python Anda menjadi aplikasi Windows.

Buka Terminal / CMD / PowerShell di folder proyek Anda.

Install PyInstaller (jika belum):

Bash

pip install pyinstaller
Jalankan perintah ini untuk membuat .exe:

Bash

pyinstaller --noconsole --onefile --name "ToDoManager" app.py
--noconsole: Agar tidak muncul layar hitam (terminal) di belakang aplikasi.

--onefile: Menggabungkan semua file menjadi 1 file .exe saja.

--name: Memberi nama aplikasi.

Tunggu proses selesai. Jika sukses, akan muncul folder dist. Di dalam folder dist itulah terdapat file ToDoManager.exe.

Catatan: File my_tasks.txt Anda tidak ikut masuk ke dalam .exe. Anda harus meng-copy file my_tasks.txt (jika ingin mempertahankan data lama) dan taruh di sebelah file .exe nanti.

Langkah 3: Memasang di Startup Windows
Agar notifikasi muncul setiap kali laptop nyala, kita masukkan aplikasi ini ke folder Startup.

Ambil file ToDoManager.exe dari folder dist.

Pindahkan file tersebut ke folder yang aman (misalnya buat folder C:\Apps\ToDoList). Jangan biarkan di folder download/temp.

Klik kanan pada ToDoManager.exe -> Pilih Create Shortcut (Buat Pintasan).

Tekan tombol Windows + R di keyboard.

Ketik: shell:startup lalu tekan Enter. (Folder Startup akan terbuka).

Pindahkan (Cut & Paste) shortcut yang tadi Anda buat ke dalam folder Startup tersebut.
