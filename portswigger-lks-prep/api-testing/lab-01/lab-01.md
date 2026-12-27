# Exploiting an API endpoint using documentation

> **Lab Description:** To solve the lab, find the exposed API documentation and `delete` carlos. You can log in to your own account using the following credentials: `wiener:peter`.

## 1. Lab Overview

| Property             | Detail                                                                                                                   |
| :------------------- | :----------------------------------------------------------------------------------------------------------------------- |
| **Category**         | Exposed API Doc                                                                                                          |
| **Difficulty Level** | Apprentice                                                                                                               |
| **Lab URL**          | [PortSwigger Lab Link](https://portswigger.net/web-security/api-testing/lab-exploiting-api-endpoint-using-documentation) |
| **Status**           | Solved                                                                                                              |
| **Date Completed**   |  2026-12-27                                                                                                                        |
| **Objective**        | Menemukan API Documentation terekspos, lalu menghapus user `carlos`.                                                     |

## 2. Reconnaissance

Terdapat sebuah website e-commerce sebagai berikut:

![1](./images/Screenshot_2026-12-27_16-12-24.png)

Lalu terdapat halaman login sebagai berikut:

![2](./images/Screenshot_2026-12-27_16-18-43.png)

Selanjutnya login menggunakan kredensial `wiener:peter` dan capture request menggunakan burp suite

![3](./images/Screenshot_2026-12-27_16-21-00.png)

![4](./images/Screenshot_2026-12-27_16-24-31.png)

## 3. Enumeration

### 3.1 API Enumeration

Saya menggunakan FFUF untuk melakukan api enumeration menggunakan wordlists [ini](https://github.com/danielmiessler/SecLists/blob/master/Discovery/Web-Content/common.txt) dan perintah berikut:

```bash
ffuf -w /usr/share/wordlists/SecLists/Discovery/Web-Content/common.txt -u https://0a4e00680457c5a981a6675a0059001e.web-security-academy.net/FUZZ -H "Cookie: session=QM86XRmD2ptOCuMwJk90CTOGLIJd2rRJ" -t 10 -o api-dump-01.json -ac
```

![5](./images/Screenshot_2026-12-27_17-01-28.png)

Dari hasil capture terdapat endpoint `api` dengan code status `302` artinya melakukan request ke endpoint `/api` maka browser diarahkan ke halaman `api`. Informasi tersebut petunjuk yang menarik karena mungkin berhubungan dengan dokumentasi API yang terekspos. Setelah itu saya lanjutkan untuk mengunjungi `/api` dan menemukan dokumentasi REST API.

![6](./images/Screenshot_2026-12-27_19-03-35.png)

Lalu saya lakukan tes terhadap masing-masing endpoint api sebagai berikut:

| No  | Foto                                              |
| --- | ------------------------------------------------- |
| 1   | ![7](./images/Screenshot_2026-12-27_19-11-18.png) |
| 2   | ![8](./images/Screenshot_2026-12-27_19-12-18.png) |
| 3   | ![9](./images/Screenshot_2026-12-27_19-12-48.png) |


## 4. Vulnerability

Kerentanan disebabkan oleh halaman api dokumentasi yang terbuka secara publik sehingga user non admin bisa mengetahui endpoint sensitif tertentu.

![6](./images/Screenshot_2026-12-27_19-03-35.png)

Selanjutnya api tidak membatasi siapa saja user yang boleh melakukan request, sehingga api bocor dan dapat diakses oleh user non admin.

## 5. Exploitation

Saya capture request menggunakan burp suite, sebelumnya saya menghapus session cookie yang menumpuk di header saya, lalu request ulang ke endpoint `/api/user/carlos`.

![7](./images/Screenshot_2026-12-27_19-35-37.png)

Selanjutnya saya mengirimkan request `DELETE` terhadap user carlos pada burp repeater

![8](./images/Screenshot_2026-12-27_19-35-56.png)

Setelah itu melanjutkan request ke browser

![9](./images/Screenshot_2026-12-27_19-46-37.png)
