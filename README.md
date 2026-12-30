# 🧵 s21_string+

> A complete, hand-rolled implementation of the C standard `string.h` library — plus `sprintf`, `sscanf`, and custom string utility functions — written from scratch in pure C11.

[![Language](https://img.shields.io/badge/language-C11-blue.svg)](https://en.wikipedia.org/wiki/C11_(C_standard_revision))
[![Standard](https://img.shields.io/badge/standard-POSIX.1--2017-lightgrey.svg)](https://pubs.opengroup.org/onlinepubs/9699919799/)
[![Style](https://img.shields.io/badge/style-Google%20C%2B%2B-orange.svg)](https://google.github.io/styleguide/cppguide.html)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

---

## Letterpress · optional local demo

Run `python3 demo/server.py` from the repository root on Linux with Python 3.10+ and a C11 compiler (`cc`). Open [127.0.0.1:8213](http://127.0.0.1:8213/). The demo builds into a temporary directory, listens only on the loopback interface and uses no third-party Python packages. Press Ctrl+C to stop it.

Uppercase and lowercase transform ASCII letters. Trim removes leading and trailing ASCII whitespace. Append inserts a suffix at the byte length of the UTF-8 input. The hex view shows the first 24 output bytes.

## 📖 About

`s21_string+` is a pet project where I reimplemented the entire `string.h` standard library from scratch — no calls to the originals allowed. On top of that, I built my own versions of `sprintf` and `sscanf` with full format-specifier support, plus a handful of C#-inspired string utilities like `to_upper`, `to_lower`, `insert`, and `trim`.

The goal was to deeply understand how these functions work under the hood, practise working with raw memory and pointers, and produce a well-tested, production-grade static library.

---

## ✨ Features

| Category | What's Implemented |
|---|---|
| **Memory functions** | `memchr`, `memcmp`, `memcpy`, `memset` |
| **String functions** | `strncat`, `strchr`, `strncmp`, `strncpy`, `strcspn`, `strerror`, `strlen`, `strpbrk`, `strrchr`, `strstr`, `strtok` |
| **Formatted I/O** | `s21_sprintf` with full flag/width/precision/length support |
| **Formatted Input** | `s21_sscanf` with full specifier parsing |
| **Extras** | `to_upper`, `to_lower`, `insert`, `trim` |

### `sprintf` / `sscanf` Specifiers

`c`, `d`, `i`, `e`, `E`, `f`, `g`, `G`, `o`, `s`, `u`, `x`, `X`, `p`, `n`, `%`

### Flags, Width, Precision, Length

| Flags | `-` `+` `(space)` `#` `0` |
|---|---|
| Width | `(number)` `*` |
| Precision | `.(number)` `.*` |
| Length | `h` `l` `L` |

---

## 🏗️ Project Structure

```
src/
├── s21_string.h            # Public API header
├── s21_string.c            # Core string functions (memchr, strchr, strlen, strtok, …)
├── s21_another_string.c    # Additional string functions (strncat, strncpy, strncmp, …)
├── s21_comprehensive.c     # Comprehensive helper utilities
├── s21_sprintf.c           # sprintf implementation with full flag/width/precision support
├── s21_sscanf.c            # sscanf implementation with full specifier parsing
├── s21_string_bonus.c      # Bonus: to_upper, to_lower, insert, trim
├── s21_string_test.c       # Unit tests (Check framework)
└── Makefile
```

---

## 🚀 Getting Started

### Prerequisites

- `gcc` (C11 support)
- `make`
- [`Check`](https://libcheck.github.io/check/) unit-testing library

On macOS:
```bash
brew install check
```

On Ubuntu/Debian:
```bash
sudo apt-get install check
```

### Build

```bash
cd src
make all           # Build the static library s21_string.a
```

### Run Tests

```bash
make test          # Compile and run unit tests
```

### Coverage Report

```bash
make gcov_report   # Generate HTML coverage report (opens in browser)
```

### Clean

```bash
make clean
```

---

## 🧪 Testing

Unit tests are written using the [Check](https://libcheck.github.io/check/) framework and cover **≥ 80%** of every function. Each test compares the output of `s21_*` functions directly against the standard library to ensure 100% behavioural compatibility.

---

## 🧠 Key Implementation Notes

- **`strerror`** — Contains hand-written error message arrays for both macOS and Linux, selected at compile time via preprocessor directives (`#ifdef __APPLE__` / `#ifdef __linux__`).
- **`sprintf` / `sscanf`** — Implemented using a custom format-string parser that handles nested flags, dynamic width/precision (`*`), and all length modifiers.
- **Memory safety** — All functions handle NULL inputs and edge cases (zero-length strings, empty format strings, etc.) consistently with the standard library behaviour.
- **No standard string functions** used internally (except inside unit tests for comparison).

---

## 📐 API Quick Reference

```c
// Memory
void *s21_memchr(const void *str, int c, size_t n);
int   s21_memcmp(const void *str1, const void *str2, size_t n);
void *s21_memcpy(void *dest, const void *src, size_t n);
void *s21_memset(void *str, int c, size_t n);

// Strings
char   *s21_strncat(char *dest, const char *src, size_t n);
char   *s21_strchr(const char *str, int c);
int     s21_strncmp(const char *str1, const char *str2, size_t n);
char   *s21_strncpy(char *dest, const char *src, size_t n);
size_t  s21_strcspn(const char *str1, const char *str2);
char   *s21_strerror(int errnum);
size_t  s21_strlen(const char *str);
char   *s21_strpbrk(const char *str1, const char *str2);
char   *s21_strrchr(const char *str, int c);
char   *s21_strstr(const char *haystack, const char *needle);
char   *s21_strtok(char *str, const char *delim);

// Formatted I/O
int s21_sprintf(char *str, const char *format, ...);
int s21_sscanf(const char *str, const char *format, ...);

// Extras
void *s21_to_upper(const char *str);
void *s21_to_lower(const char *str);
void *s21_insert(const char *src, const char *str, size_t start_index);
void *s21_trim(const char *src, const char *trim_chars);
```

---

## 🤝 Contributing

Pull requests are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## 📜 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
