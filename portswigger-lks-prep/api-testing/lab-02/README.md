# Finding and exploiting an unused API endpoint

> **Lab Description:** To solve the lab, exploit a hidden API endpoint to buy a **Lightweight l33t Leather Jacket**. You can log in to your own account using the following credentials: `wiener:peter`.

## 1. Lab Overview

| Property             | Detail                                                                                                      |
| :------------------- | :---------------------------------------------------------------------------------------------------------- |
| **Category**         |                                                                                                             |
| **Difficulty Level** | Practitioner                                                                                                |
| **Lab URL**          | [PortSwigger Lab Link](https://portswigger.net/web-security/api-testing/lab-exploiting-unused-api-endpoint) |
| **Status**           | Solved                                                                              |
| **Date Completed**   | 2026-12-28                                                                                                             |
| **Objective**        | Menemukan endpoint API tersembunyi untuk membeli **Lightweight l33t Leather Jacket**.                          |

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

Permintaan checkout ditolak karena store credit yang tidak cukup untuk membayar harga jacket. Solusi yang bisa dicoba adalah mengubah harga jacket agar menjadi murah.

## 3. Enumeration

### 3.1 API Enumeration



## 4. Vulnerability

## 5. Exploitation
