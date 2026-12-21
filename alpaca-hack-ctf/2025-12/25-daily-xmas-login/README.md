# XMAS Login

## 1. Overview

![1](./images/Screenshot_2026-12-21_08-05-51.png)

**Link challenge:** [https://alpacahack.com/challenges/xmas-login](https://alpacahack.com/challenges/xmas-login)

**Target:** [http://34.170.146.252:39759/](http://34.170.146.252:39759/)

## 2. Reconnaisance

Website memiliki halaman login sebagai berikut:

![2](./images/Screenshot_2026-12-21_08-07-05.png)

Lalu saya mencoba login menggunakan username `alpaca:alpaca123`

![3](./images/Screenshot_2026-12-21_08-10-38.png)

Setelah submit akan menampilkan Eksekusi Query SQL dan response server, selain website diberikan attachment sebagai berikut:

![4](./images/Screenshot_2026-12-21_08-16-13.png)

## 3. Enumeration

Request website ketika pertama kali dibuka di tangkap oleh `app.get('/')` berikut: 

![5](./images/Screenshot_2026-12-21_08-19-09.png)

Selanjutnya, request login ditangkap dan ditangani oleh `app.post('/login')` berikut:

![6](./images/Screenshot_2026-12-21_08-22-20.png)

Didalam code berikut hanya memvalidasi panjang dari `username` & `password` yang di input oleh user melalui permintaan login 

```python
if len(username) > 12 or len(password) > 48:
    return "Your input is too long!"
```

Lalu saya mencoba memasukkan input `'` pada kolom username untuk menguji apakah input tersebut dieksekusi. Disini input yang diberikan langsung diproses menjadi query sql sehingga memicu error

![7](./images/Screenshot_2026-12-21_08-33-39.png)

## 4. Vulnerabillity

Website rentan terhadap `SQL Injection`, hal ini disebabkan form hanya memvalidasi panjang username & password, sehingga mengabaikan payload berbahaya seperti `',--` dan lain-lain.

```python
if len(username) > 12 or len(password) > 48:
    return "Your input is too long!"
```

Lalu, pada query `SELECT WHERE` statement dari SQL langsung dieksekusi mentah-mentah tanpa diberi pengaman berupa prepared statement.

```python
 query = (
        f"SELECT * FROM users WHERE username='{username}' AND password='{password}';"
    )
```

## 5. Exploitation
```python
    if user[0] == "alpaca":
        return f"Hello, alpaca! Here is your flag: {FLAG_1}"
    elif user[0] == "reindeer":
        return f"Hello, reindeer! Here is your flag: {FLAG_2}"
    elif user[0] == "santa_claus_admin":
        return f"Hello, santa_claus_admin! Here is your flag: {FLAG_3}"
```

Berdasarkan kode diatas perlu mengumpulkan 3 flag dari username yang berbeda dan menyusunnya, berikut langkah-langkahnya

### 5.1 alpaca login

![8](./images/Screenshot_2026-12-21_08-39-40.png)

Flag: Alpaca{M3rry_Xmas!_Th1s_

### 5.2 reindeer login
![9](./images/Screenshot_2026-12-21_11-44-30.png)

Flag: is_4_g1ft_fr0m_santa!_an

### 5.3 santa_claus_admin login
Karena input username hanya menerima hingga 12 karakter, jika menggunakan payload SQL biasa akan ditolak sehingga perlu menggunakan SQL Union

![10](./images/Screenshot_2026-12-21_13-04-01.png)

Flag: d_Happy_N3w_Year_2026!!}

### 5.4 Final
Final flag: Alpaca{M3rry_Xmas!_Th1s_is_4_g1ft_fr0m_santa!_and_Happy_N3w_Year_2026!!}

![final](./images/Screenshot_2026-12-21_13-06-12.png)