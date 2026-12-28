# Finding and exploiting an unused API endpoint

> **Lab Description:** To solve the lab, exploit a hidden API endpoint to buy a **Lightweight l33t Leather Jacket**. You can log in to your own account using the following credentials: `wiener:peter`.

## 1. Lab Overview

| Property             | Detail                                                                                                      |
| :------------------- | :---------------------------------------------------------------------------------------------------------- |
| **Category**         | Flawed API Design                                                                                           |
| **Difficulty Level** | Practitioner                                                                                                |
| **Lab URL**          | [PortSwigger Lab Link](https://portswigger.net/web-security/api-testing/lab-exploiting-unused-api-endpoint) |
| **Status**           | Solved                                                                                                      |
| **Date Completed**   | 2026-12-28                                                                                                  |
| **Objective**        | Menemukan endpoint API tersembunyi untuk membeli **Lightweight l33t Leather Jacket**.                       |

## 2. Reconnaissance

Terdapat halaman website e-commerce sebagai berikut:

![1](./images/Screenshot_2026-12-27_22-38-47.png)

Lalu halaman login sebagai berikut:

![2](./images/Screenshot_2026-12-27_22-40-22.png)

Selanjutnya saya melakukan login menggunakan kredensial `wiener:peter`

![3](./images/Screenshot_2026-12-27_22-40-36.png)

![4](./images/Screenshot_2026-12-27_22-41-29.png)

Setelah berhasil login akan masuk ke halaman dashboard dan mendapat store credit sebesar $0.00. Namun harga jacket adalah $1337.00.

![5](./images/Screenshot_2026-12-27_22-46-23.png)

Lalu saya masukkan keranjang dan melakukan order

![6](./images/Screenshot_2026-12-27_22-57-20.png)

![7](./images/Screenshot_2026-12-27_22-57-57.png)

Permintaan checkout ditolak karena store credit yang tidak cukup untuk membayar harga jacket. Solusi yang bisa dicoba adalah mengubah harga jacket agar menjadi murah. Selanjutnya saya mencoba untuk mencari api documentation sebagai berikut:

| endpoint                | response             |
| ----------------------- | -------------------- |
| GET /api                | HTTP/2 404 Not Found |
| GET /swagger/index.html | HTTP/2 404 Not Found |
| GET /openapi.json       | HTTP/2 404 Not Found |

## 3. Enumeration

### 3.1 API Enumeration

Selanjutnya saya menangkap request ketika produk dimuat misalnya `Lightweight l33t Leather Jacket`. Detail produk diambil melalui endpoint `GET /product?productId=1`.

![8](./images/Screenshot_2026-12-28_07-47-26.png)

Selanjutnya harga dan caption produk diambil melalui api `GET /api/products/1/price`.

![9](./images/Screenshot_2026-12-28_07-48-31.png)

Lalu saya mencoba mengubah produk 1 menjadi 2 hasilnya detail harga dan caption produk 2 yang diambil artinya detail produk menempel pada api tersebut.

![10](./images/Screenshot_2026-12-28_07-53-07.png)

![11](./images/Screenshot_2026-12-28_07-53-20.png)

## 4. Vulnerability

Titik kerentanan pada website ini adalah terdapat api yang berlebihan yaitu `/api/products/id/price` sebagai jalan masuk untuk mengambil harga, seharusnya cukup menggunakan `/api/products/id` untuk mengambil semua detail produk.

## 5. Exploitation

Saya mengubah method REST API menjadi `PATCH` pada endpoint `GET /api/products/1/price`. Lalu menambahkan header `Content-Type: application/json` dan `{"price": 0}`

![12](./images/Screenshot_2026-12-28_08-31-36.png)

![13](./images/Screenshot_2026-12-28_08-31-21.png)

Selanjutnya saya meneruskan request ke browser, dan hasilnya harga jacket berhasil diubah ke `$0.00`.

![14](./images/Screenshot_2026-12-28_08-34-00.png)

Lalu saya tambahkan ke keranjang dan checkout

![15](./images/Screenshot_2026-12-28_08-36-20.png)

![16](./images/Screenshot_2026-12-28_07-27-14.png)
