"""다국어 지원 모듈 | Internationalization module"""

MESSAGES = {
    "ko": {
        "title": "PyCryptor - 암복호화 도구",
        "encrypt_text": "텍스트 암호화",
        "decrypt_text": "텍스트 복호화",
        "encrypt_file": "파일 암호화",
        "decrypt_file": "파일 복호화",
        "gen_key": "암호화 키 생성",
        "success_encrypt": "암호화 완료",
        "success_decrypt": "복호화 완료",
        "success_keygen": "키 생성 완료",
        "error_key_missing": "키 파일이 필요합니다. --key 옵션을 지정하세요.",
        "error_file_not_found": "파일을 찾을 수 없습니다",
        "error_decrypt_failed": "복호화 실패 - 키가 올바르지 않거나 손상된 데이터입니다",
        "error_algorithm": "지원하지 않는 알고리즘입니다",
        "input_text": "암호화할 텍스트를 입력하세요",
        "output_text": "복호화된 텍스트",
        "key_saved": "키가 저장되었습니다",
        "confirm_overwrite": "이미 존재하는 파일을 덮어쓰시겠습니까?",
        "lang_set": "언어가 설정되었습니다",
        "help_algorithm": "암호화 알고리즘 선택 (fernet, aes, base64)",
        "help_key": "암호화 키 파일 경로",
        "help_output": "출력 파일 경로",
        "help_lang": "언어 선택 (ko, en)",
    },
    "en": {
        "title": "PyCryptor - Encryption Tool",
        "encrypt_text": "Encrypt Text",
        "decrypt_text": "Decrypt Text",
        "encrypt_file": "Encrypt File",
        "decrypt_file": "Decrypt File",
        "gen_key": "Generate Encryption Key",
        "success_encrypt": "Encryption complete",
        "success_decrypt": "Decryption complete",
        "success_keygen": "Key generation complete",
        "error_key_missing": "Key file required. Use --key option.",
        "error_file_not_found": "File not found",
        "error_decrypt_failed": "Decryption failed - wrong key or corrupted data",
        "error_algorithm": "Unsupported algorithm",
        "input_text": "Enter text to encrypt",
        "output_text": "Decrypted text",
        "key_saved": "Key saved successfully",
        "confirm_overwrite": "Overwrite existing file?",
        "lang_set": "Language set",
        "help_algorithm": "Encryption algorithm (fernet, aes, base64)",
        "help_key": "Path to key file",
        "help_output": "Output file path",
        "help_lang": "Language selection (ko, en)",
    },
}


class I18n:
    def __init__(self, lang: str = "ko"):
        self.lang = lang if lang in MESSAGES else "ko"

    def t(self, key: str) -> str:
        return MESSAGES[self.lang].get(key, key)

    def set_lang(self, lang: str):
        if lang in MESSAGES:
            self.lang = lang


i18n = I18n()
