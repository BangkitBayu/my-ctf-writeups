# Func Array

## 1. Overview

![1](./images/Screenshot_2026-12-21_13-51-29.png)

**Link challenge:** [https://alpacahack.com/challenges/xmas-login](https://alpacahack.com/challenges/xmas-login)

**Target:** [http://34.170.146.252:39759/](http://34.170.146.252:39759/)

## 2. Reconnaisance

### 2.1 Binary Information

```bash
file chal && checksec --file=chal
chal: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=f6168e6b82d1c99a81c9a9c8cae380d9a96de063, for GNU/Linux 3.2.0, not stripped
RELRO           STACK CANARY      NX            PIE             RPATH      RUNPATH	Symbols		FORTIFY	Fortified	Fortifiable	FILE
Partial RELRO   No canary found   NX enabled    No PIE          No RPATH   No RUNPATH   46 Symbols	  No	0		1		chal

```

### 2.2 Program Running

![2](./images/Screenshot_2026-12-21_13-57-17.png)

Ketika program dijalankan menerima input `0-2`, jika lewat akan memicu `Segmentation Fault`.

### 2.3 Files

![3](./images/Screenshot_2026-12-21_14-03-18.png)

## 3. Enumeration

```c
int main() {
	setvbuf(stdin, NULL, _IONBF, 0);
	setvbuf(stdout, NULL, _IONBF, 0);

	vuln();

	win();

	return 0;
}
```

Saat program dijalankan, `main()` hanya menjalankan `vuln()` walaupun juga memanggil `win()`. Hal ini disebabkan karena vuln langsung terminated proses menggunakan `exit` sebelum ret ke main.

```c
void vuln() {
	void (*alpaca_functions[3])() = {
		alpaca_function0,
		alpaca_function1,
		alpaca_function2};

	unsigned int choice;
	printf("Select an alpaca function index: ");
	scanf("%u", &choice);

	alpaca_functions[choice]();

	exit(0);
}
```

vuln menginisialisasi 3 function pointer berikut:

```c
void (*alpaca_functions[3])() = {
		alpaca_function0,
		alpaca_function1,
		alpaca_function2};
```

Pada disassemble

```bash
0x000000000040126c <+21>:	mov    QWORD PTR [rbp-0x8],rax
   0x0000000000401270 <+25>:	xor    eax,eax
   0x0000000000401272 <+27>:	lea    rax,[rip+0xffffffffffffff5d]        # 0x4011d6 <alpaca_function0>
   0x0000000000401279 <+34>:	mov    QWORD PTR [rbp-0x20],rax
   0x000000000040127d <+38>:	lea    rax,[rip+0xffffffffffffff6c]        # 0x4011f0 <alpaca_function1>
   0x0000000000401284 <+45>:	mov    QWORD PTR [rbp-0x18],rax
   0x0000000000401288 <+49>:	lea    rax,[rip+0xffffffffffffff7b]        # 0x40120a <alpaca_function2>
   0x000000000040128f <+56>:	mov    QWORD PTR [rbp-0x10],rax
```

Lalu, `choice` yang di input kan oleh user akan disimpan kedalam stack `rax`

![4](./images/Screenshot_2026-12-21_18-10-43.png)

choice yang sudah tersimpan akan digunakan untuk mengakses function pointer berdasarkan index

```c
alpaca_functions[choice]();
```

Pada disasemble fungsi yang dipilih dipindah kedalam `rdx`.

```bash
0x00000000004012c7 <+112>:	mov    rdx,QWORD PTR [rbp+rax*8-0x20]
```

## 4. Vulnerabillity

Titik kerentanan pada program adalah tidak ada validasi batas maksimum atau minimum pada parameter yang dijadikan argumen ketika akses function pointer.

```c
alpaca_functions[choice]();
```

Sehingga pilihan angka berapapun dapat mengakses program diluar function pointer yang ditetapkan.

## 5. Exploitation

Saya scripting menggunakan python untuk memudahkan perhitungan alamat memori

```python
rbp = 0x7fffffffd530

def choice_fp(rbp, c):
    result_addr =  hex(rbp + (c * 8 ) - 0x20)
    return result_addr

for i in range(0,11):
    print(f"[{i}/10]: {choice_fp(rbp,i)}")
```

Lalu saya jalankan

![5](./images/Screenshot_2026-12-21_18-36-18.png)

Lalu saya cetak data disekitar Stack Pointer `rsp`. Pada `rbp+008` adalah alamat return address ke `main()`

![6](./images/Screenshot_2026-12-21_18-38-59.png)

Cocok dengan alamat yang dihasilkan ketika memilih index ke-5, artinya dengan memberi input `5` ketika program berjalan akan return kembali `main()` dan mengeksekusi `win()` tanpa terkena terminated process oleh exit `vuln()`

![7](./images/Screenshot_2026-12-21_18-36-19.png)

![8](./images/Screenshot_2026-12-21_18-47-15.png)

![9](./images/Screenshot_2026-12-21_15-44-11.png)

Flag: Alpaca{retaddr_with_out_of_bounds_function_pointer}