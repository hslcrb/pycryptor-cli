<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/CLI-Termux-green?style=for-the-badge&logo=android&logoColor=white" alt="Termux"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="License"/>
  <img src="https://img.shields.io/badge/Crypto-AES--256+-red?style=for-the-badge&logo=lock&logoColor=white" alt="Crypto"/>
  <img src="https://img.shields.io/badge/i18n-KO--EN-blueviolet?style=for-the-badge" alt="i18n"/>
</p>

<h1 align="center">
  <code>╔══════════════════════════════════════╗</code><br>
  <code>║     🔐  P Y C R Y P T O R  🔐      ║</code><br>
  <code>║     CLI 암복호화 도구 v1.0.0        ║</code><br>
  <code>╚══════════════════════════════════════╝</code>
</h1>

<p align="center">
  <strong>터미널에서 텍스트·파일 암복호화와 Base64 변환</strong><br>
  <sub>Fernet · AES-256-CBC · Base64 | 한/영 이중 언어 지원</sub>
</p>

<p align="center">
  <a href="#installation">설치</a> •
  <a href="#commands">명령어</a> •
  <a href="#algorithms">알고리즘</a> •
  <a href="#architecture">아키텍처</a> •
  <a href="#examples">예시</a> •
  <a href="#contributing">기여</a>
</p>

---

## 📖 소개 | About

**PyCryptor**는 터미널 환경에서 바로 사용할 수 있는 텍스트/파일 암복호화 CLI 도구입니다.

> **🛠 개발 환경:** Android **Termux**의 **Ubuntu (proot-distro)** 세션에서 **[opencode](https://opencode.ai)** AI 에이전트와 협업하여 개발되었습니다.  
> 이 개발 환경 기록은 도구의 보안 인증이나 운영 검증을 뜻하지 않습니다.

[한·영·일 통합 개발기](docs/integrated-history/history.md)에는 구현과 실제 수행한 검사의 범위가 있습니다. 기존 조사에서 11개 검사 중 8개가 통과했고 비밀번호 누락의 종료 코드, 기존 출력 파일 보존, 키의 콘솔 비노출 3개가 실패했습니다. 이번 README 점검에서 이를 고치거나 보안 시험을 다시 실행한 것은 아닙니다.

### ✨ 핵심 특징

| 특징 | 설명 |
|------|------|
| 🔑 **암호화 2종과 인코딩** | Fernet, 비밀번호 기반 AES-256-CBC, Base64 변환 |
| 📁 **파일 & 텍스트** | 파일 암복호화 + 텍스트 인라인 암복호화 |
| 🌐 **한/영 이중 언어** | `--lang ko` / `--lang en` 실시간 전환 |
| 🔐 **키 파일 관리** | 키 파일 생성과 POSIX 권한 설정. 콘솔 출력의 키 노출은 기존 검증에서 남은 문제 |
| ⚡ **경량 CLI** | 클릭 기반, 설치 후 즉시 사용 |

---

<a id="installation"></a>

## 🚀 설치 | Installation

### 방법 1: 소스에서 설치

```bash
git clone https://github.com/hslcrb/pycryptor-cli.git
cd pycryptor-cli
pip install -e .
```

### 방법 2: 직접 실행

```bash
git clone https://github.com/hslcrb/pycryptor-cli.git
cd pycryptor-cli
python -m pycryptor.cli --help
```

### 의존성 | Dependencies

```
Python >= 3.10
cryptography >= 42.0
click >= 8.1
```

---

<a id="commands"></a>

## 📋 전체 명령어 레퍼런스 | Full Command Reference

### `pycryptor enc` — 암호화 | Encrypt

```bash
# 텍스트 암호화 (Fernet)
pycryptor enc -a fernet -k my.key
> 암호화할 텍스트를 입력하세요: Hello World
> 암호화 완료:
> gAAAAABl...

# 파일 암호화 (Fernet)
pycryptor enc -a fernet -k my.key secret.txt -o secret.txt.enc

# 파일 암호화 (AES-256-CBC, 비밀번호 기반)
pycryptor enc -a aes --password secret.txt -o secret.txt.enc
> 비밀번호: ********

# Base64 인코딩
pycryptor enc -a base64 secret.txt -o secret.txt.b64
```

| 옵션 | 단축 | 설명 | 기본값 |
|------|------|------|--------|
| `--algorithm` | `-a` | 암호화 알고리즘 (`fernet`, `aes`, `base64`) | `fernet` |
| `--key` | `-k` | 키 파일 경로 | 임시 키 생성 |
| `--output` | `-o` | 출력 파일 경로 | `{input}.enc` |
| `--password` | `-p` | AES 비밀번호 입력 활성화 | `False` |

### `pycryptor dec` — 복호화 | Decrypt

```bash
# 텍스트 복호화 (Fernet)
pycryptor dec -a fernet -k my.key
> 암호문: gAAAAABl...

# 파일 복호화 (Fernet)
pycryptor dec -a fernet -k my.key secret.txt.enc -o secret.txt

# 파일 복호화 (AES-256-CBC)
pycryptor dec -a aes --password secret.txt.enc -o secret.txt
> 비밀번호: ********

# Base64 디코딩
pycryptor dec -a base64 secret.txt.b64 -o secret.txt
```

| 옵션 | 단축 | 설명 | 기본값 |
|------|------|------|--------|
| `--algorithm` | `-a` | 암호화 알고리즘 | `fernet` |
| `--key` | `-k` | 키 파일 경로 | 필수 (fernet) |
| `--output` | `-o` | 출력 파일 경로 | `{input}` 확장자 제거 |
| `--password` | `-p` | AES 비밀번호 입력 활성화 | `False` |

### `pycryptor keygen` — 키 생성 | Generate Key

```bash
# Fernet 키 생성
pycryptor keygen -a fernet -o my.key

# AES 키 생성 (256-bit 랜덤)
pycryptor keygen -a aes -o aes.key
```

| 옵션 | 단축 | 설명 | 기본값 |
|------|------|------|--------|
| `--algorithm` | `-a` | 알고리즘 (`fernet`, `aes`) | `fernet` |
| `--output` | `-o` | 키 파일 경로 | `{algorithm}.key` |

### `pycryptor algos` — 알고리즘 목록 | List Algorithms

```bash
pycryptor algos
```

### 글로벌 옵션 | Global Options

| 옵션 | 단축 | 설명 | 기본값 |
|------|------|------|--------|
| `--lang` | - | 언어 선택 (`ko`, `en`) | `ko` |
| `--version` | - | 버전 표시 | - |
| `--help` | `-h` | 도움말 표시 | - |

---

<a id="algorithms"></a>

## 🔐 지원 알고리즘 | Supported Algorithms

| 처리 방식 | 입력 | 현재 구현의 범위 |
| --- | --- | --- |
| **Fernet** | 키 파일 | `cryptography.fernet.Fernet`을 사용한 인증 암호화. 도구 전체의 키 관리·출력 정책 검증과는 별개 |
| **AES-256-CBC** | 비밀번호 + Salt | PBKDF2로 키를 유도하며 별도의 인증 태그/MAC가 없는 CBC 구현. 암호문의 무결성을 검증하는 인증 암호화가 아님 |
| **Base64** | 키 없음 | 인코딩·디코딩이며 비밀을 보호하는 암호화가 아님 |

구현은 [crypto.py](pycryptor/crypto.py), 관찰된 실패와 남은 검증은 [통합 개발기](docs/integrated-history/history.md)에서 확인합니다. 알고리즘에 별점을 매겨 도구의 보안성을 보증하지 않습니다.

---

<a id="architecture"></a>

## 🏗 아키텍처 (ERD) | Architecture

```mermaid
graph TB
    subgraph CLI["🖥️ CLI 레이어 (cli.py)"]
        C1["pycryptor enc"]
        C2["pycryptor dec"]
        C3["pycryptor keygen"]
        C4["pycryptor algos"]
    end

    subgraph I18N["🌐 다국어 (i18n.py)"]
        I1["한국어 KO"]
        I2["영어 EN"]
    end

    subgraph CORE["🔑 핵심 모듈 (crypto.py)"]
        F["FernetCrypto"]
        A["AESCrypto"]
        B["Base64Crypto"]
    end

    subgraph KEY["🗝️ 키 관리 (keygen.py)"]
        KG["generate_key()"]
        SV["save_key()"]
        LD["load_key()"]
    end

    subgraph ALGO["📦 알고리즘 레지스트리"]
        AR["ALGORITHMS dict"]
    end

    subgraph DEPS["📦 외부 의존성"]
        D1["cryptography"]
        D2["click"]
    end

    CLI --> I18N
    CLI --> CORE
    CLI --> KEY
    CORE --> ALGO
    ALGO --> F
    ALGO --> A
    ALGO --> B
    F --> D1
    A --> D1
    KEY --> D1
    CLI --> D2
```

```mermaid
classDiagram
    class FernetCrypto {
        +generate_key() bytes
        +encrypt(data, key) bytes
        +decrypt(data, key) bytes
    }

    class AESCrypto {
        -SALT_SIZE: int = 16
        -IV_SIZE: int = 16
        -KEY_SIZE: int = 32
        -ITERATIONS: int = 480000
        -_derive_key(password, salt) bytes
        +encrypt(data, password) bytes
        +decrypt(data, password) bytes
    }

    class Base64Crypto {
        +encode(data) bytes
        +decode(data) bytes
    }

    class KeyManager {
        +generate_key(algorithm) bytes
        +save_key(key, path) Path
        +load_key(path) bytes
        +generate_and_save(algorithm, path) bytes
    }

    class I18n {
        -lang: str
        -messages: dict
        +t(key) str
        +set_lang(lang)
    }

    class CLI {
        +main(ctx)
        +encrypt_cmd()
        +decrypt_cmd()
        +keygen_cmd()
        +algos_cmd()
    }

    FernetCrypto ..|> KeyManager : uses
    AESCrypto ..|> KeyManager : uses
    CLI --> FernetCrypto
    CLI --> AESCrypto
    CLI --> Base64Crypto
    CLI --> KeyManager
    CLI --> I18n
```

```mermaid
flowchart LR
    A["📝 입력\n(텍스트/파일)"] --> B{"알고리즘\n선택"}
    B -->|fernet| C["🔑 Fernet\n+ HMAC-SHA256"]
    B -->|aes| D["🔒 AES-256-CBC\n+ PBKDF2 KDF"]
    B -->|base64| E["📋 Base64\n인코딩"]
    C --> F["📦 출력\n(암호문/파일)"]
    D --> F
    E --> F
    F --> G{"복호화"}
    G -->|fernet| H["🔑 키 파일"]
    G -->|aes| I["🔑 비밀번호"]
    G -->|base64| J["📋 자동"]
    H --> K["📝 평문 복원"]
    I --> K
    J --> K
```

---

<a id="examples"></a>

## 💡 사용 예시 | Usage Examples

### 예시 1: 문서 보호

```bash
# 키 생성
$ pycryptor keygen -a fernet -o doc.key

  PyCryptor v1.0.0
  ────────────────────────────────────────
  키 생성 완료: doc.key
  Algorithm: fernet
  Key: w2JZJr8H3rLIZv4ORU4Juo7EzoejJ8xN_NIKDNFETWU=

# 문서 암호화
$ pycryptor enc -a fernet -k doc.key resume.pdf -o resume.pdf.enc

  암호화 완료: resume.pdf -> resume.pdf.enc

# 문서 복호화
$ pycryptor dec -a fernet -k doc.key resume.pdf.enc -o resume.pdf

  복호화 완료: resume.pdf.enc -> resume.pdf
```

### 예시 2: 메모 전송

```bash
# 영어 모드로 텍스트 암호화
$ pycryptor --lang en enc -a fernet -k secret.key

  PyCryptor v1.0.0
  ────────────────────────────────────────
  Enter text to encrypt: Meeting at 3PM tomorrow
  Encryption complete:
  gAAAAABk...

# 상대방은 복호화
$ pycryptor --lang en dec -a fernet -k secret.key

  Cipher text: gAAAAABk...
  Decrypted text: Meeting at 3PM tomorrow
```

### 예시 3: 비밀번호 기반 암호화

```bash
# AES 암호화 (키 파일 없이 비밀번호만으로)
$ pycryptor enc -a aes --password important.doc

  비밀번호: ********
  암호화 완료: important.doc -> important.doc.enc

# 복호화
$ pycryptor dec -a aes --password important.doc.enc

  비밀번호: ********
  복호화 완료: important.doc.enc -> important.doc
```

---

## 📁 프로젝트 구조 | Project Structure

```
pycryptor-cli/
├── LICENSE                  # MIT 라이선스
├── README.md                # 이 문서
├── pyproject.toml           # 빌드 설정
├── pycryptor/
│   ├── __init__.py          # 패키지 초기화 (__version__)
│   ├── cli.py               # CLI 인터페이스 (Click 기반)
│   ├── crypto.py            # 핵심 암호화 모듈 (Fernet/AES/Base64)
│   ├── i18n.py              # 한/영 다국어 지원
│   └── keygen.py            # 키 생성 및 관리
└── .gitignore
```

---

## 🛠 개발 환경 | Development Environment

이 프로젝트는 다음 환경에서 개발되었습니다:

| 항목 | 상세 |
|------|------|
| **플랫폼** | Android Termux → proot-distro Ubuntu |
| **IDE/에이전트** | [opencode](https://opencode.ai) (AI CLI) |
| **언어** | Python 3.14 |
| **패키지 매니저** | pip + venv |
| **버전 관리** | Git + GitHub CLI (`gh`) |

```
┌─────────────────────────────────┐
│  Android Device                 │
│  ┌───────────────────────────┐  │
│  │  Termux                   │  │
│  │  ┌─────────────────────┐  │  │
│  │  │  Ubuntu (proot)     │  │  │
│  │  │  ┌───────────────┐  │  │  │
│  │  │  │  opencode     │  │  │  │
│  │  │  │  🤖 AI Agent  │  │  │  │
│  │  │  └───────┬───────┘  │  │  │
│  │  │          │          │  │  │
│  │  │  ┌───────▼───────┐  │  │  │
│  │  │  │  pycryptor    │  │  │  │
│  │  │  │  🔐 CLI Tool  │  │  │  │
│  │  │  └───────────────┘  │  │  │
│  │  └─────────────────────┘  │  │
│  └───────────────────────────┘  │
└─────────────────────────────────┘
```

---

<a id="contributing"></a>

## 🤝 기여 | Contributing

기여는 환영합니다!

1. Fork the repository
2. 기능 브랜치 생성 (`git checkout -b feature/amazing-feature`)
3. 커밋 (`git commit -m 'feat: 놀라운 기능 추가 | Add amazing feature'`)
4. 푸시 (`git push origin feature/amazing-feature`)
5. Pull Request 생성

### 커밋 컨벤션

```
<type>: <한글 설명> | <English description>
```

| Type | 설명 |
|------|------|
| `feat` | 새 기능 |
| `fix` | 버그 수정 |
| `docs` | 문서 |
| `style` | 코드 스타일 |
| `refactor` | 리팩토링 |
| `test` | 테스트 |

---

## 📜 라이선스 | License

MIT License - 상세는 [LICENSE](LICENSE) 참조

---

## 🙏 감사 | Acknowledgments

- [Python Cryptographic Authority](https://github.com/pyca) — `cryptography` 라이브러리
- [Click](https://click.palletsprojects.com/) — CLI 프레임워크
- [opencode](https://opencode.ai) — AI 개발 파트너
- [Termux](https://termux.dev/) — 안드로이드 터미널 환경

---

<p align="center">
  Made with 🔐 by <strong>Rheehose</strong> on Termux + opencode<br>
  <sub>모바일에서 탄생한 보안 도구</sub>
</p>
