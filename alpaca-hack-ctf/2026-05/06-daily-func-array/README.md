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

Ketika program dijalankan menerima input `0-2`, jika lebih dari itu akan mengalami `Segmentation Fault`.

### 2.3 Files

![3](./images/Screenshot_2026-12-21_14-03-18.png)

## 3. Enumeration

## 4. Vulnerabillity

## 5. Exploitation