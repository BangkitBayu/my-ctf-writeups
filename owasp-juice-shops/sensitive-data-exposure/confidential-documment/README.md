# Confidential Documment

## 1. Overview

![1](./images/Screenshot_2026-12-20_15-50-12.png)

## 2. Reconnaisance

Website memiliki halaman `About Us` seperti berikut

![2](./images/Screenshot_2026-12-20_15-36-21.png)

Lalu didalam halaman tersebut terdapat link yang mengarah ke `terms of use`

![3](./images/Screenshot_2026-12-20_15-36-22.png)

Setelah itu saya pergi ke halaman `terms of us`, website memuat sebuah dokumen markdown `legal.md`.

![4](./images/Screenshot_2026-12-20_15-37-02.png)

Dokumen tersebut dimuat dan langsung di request melalui halaman `ftp`.

```text
http://localhost:3000/ftp/legal.md
```

## 3. Enumeration

### 3.1 FTP Enumeration

Setelah itu saya pergi ke halaman `ftp` dan masuk ke dalam listing directory ftp

![5](./images/Screenshot_2026-12-20_15-38-30.png)

Sesuai dengan judul tantangan ini, saya akan menjadikan kandidat dokumen dengan ekstensi `.md` untuk di enumerasi lebih lanjut seperti berikut:

```text
acquisitions.md
announcement_encrypted.md
```

Dokumen `acquisitions.md` isinya sebagai berikut:

```text
# Planned Acquisitions

> This document is confidential! Do not distribute!

Our company plans to acquire several competitors within the next year.
This will have a significant stock market impact as we will elaborate in
detail in the following paragraph:

Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed diam nonumy
eirmod tempor invidunt ut labore et dolore magna aliquyam erat, sed diam
voluptua. At vero eos et accusam et justo duo dolores et ea rebum. Stet
clita kasd gubergren, no sea takimata sanctus est Lorem ipsum dolor sit
amet. Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed diam
nonumy eirmod tempor invidunt ut labore et dolore magna aliquyam erat,
sed diam voluptua. At vero eos et accusam et justo duo dolores et ea
rebum. Stet clita kasd gubergren, no sea takimata sanctus est Lorem
ipsum dolor sit amet.

Our shareholders will be excited. It's true. No fake news.
```

Lalu, dokumen `announcement_encrypted.md` seperti berikut:


![6](./images/Screenshot_2026-12-20_21-09-02.png)

## 4. Vulnerabillity

Celah keamanan dari website ini adalah service `FTP` atau `File Transfer Protocol` yang terekspos publik sehingga pengguna umum dapat mengakses listing directory dari `FTP` tersebut. `FTP` hanya menyediakan protokol pertukaran file dan tidak melakukan enkripsi.

## 5. Solution

Dokumen rahasia yang dicari adalah `acquisitions.md`, didalam dokumen tersebut menyebutkan rencana perusahaan yang seharusnya tidak distribusikan, kerena bersifat rahasia.

```text
# Planned Acquisitions

> This document is confidential! Do not distribute!
```

Setelah mengakses dokumen tersebut, kembali ke halaman utama dan progress akan tercatat `solved`

![7](./images/Screenshot_2026-12-20_15-39-19.png)

Setelah itu klik `Jump to related coding challenge`.

### 5.1 Find It

![8](./images/Screenshot_2026-12-20_15-41-42.png)

```text
Answer: line 1,2,3
Explained: Logika kode tersebut melakukan routing dan menyiapkan middleware untuk memproses request ftp yang masuk melalui Query Param.
```

### 5.2 Fix It

Fix 1 (false): Menonaktifkan file download dan directory listing

![9](./images/Screenshot_2026-12-20_21-36-24.png)

Fix 2 (false): Menonaktifkan directory listing, namun file masih bisa di download.

![10](./images/Screenshot_2026-12-20_21-41-07.png)

Fix 3 (false): Menonaktifkan file download, namun directory listing aktif.

![11](./images/Screenshot_2026-12-20_21-41-07.png)

Fix 4 (true): Menonaktifkan ikon pada directory listing

![12](./images/Screenshot_2026-12-20_15-42-41.png)

