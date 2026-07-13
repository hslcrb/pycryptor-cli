# PyCryptor

CLI 기반 텍스트/파일 암복호화 도구 | Text & File Encryption CLI Tool

## 설치 | Installation

```bash
pip install -e .
```

## 빠른 시작 | Quick Start

```bash
# 키 생성 | Generate key
pycryptor keygen -a fernet -o my.key

# 텍스트 암호화 | Encrypt text
pycryptor enc -a fernet -k my.key

# 텍스트 복호화 | Decrypt text
pycryptor dec -a fernet -k my.key

# 파일 암호화 | Encrypt file
pycryptor enc -a fernet -k my.key secret.txt -o secret.txt.enc

# 파일 복호화 | Decrypt file
pycryptor dec -a fernet -k my.key secret.txt.enc

# AES 암호화 (비밀번호 기반) | AES encryption (password-based)
pycryptor enc -a aes --password -o secret.txt.enc
pycryptor dec -a aes --password secret.txt.enc

# 지원 알고리즘 확인 | Check supported algorithms
pycryptor algos
```

## 지원 알고리즘 | Supported Algorithms

| Algorithm | Type | Key/Password |
|-----------|------|-------------|
| fernet | 대칭키 암호화 | 키 파일 |
| aes | AES-256-CBC | 비밀번호 |
| base64 | 인코딩 | 없음 |

## 언어 선택 | Language Selection

```bash
pycryptor --lang ko enc ...   # 한국어
pycryptor --lang en enc ...   # English
```

## 라이선스 | License

MIT
