"""CLI 인터페이스 모듈 | CLI interface module"""

import getpass
import sys

import click

from . import __version__
from .crypto import ALGORITHMS, decrypt_file, decrypt, encrypt_file, encrypt
from .i18n import i18n
from .keygen import generate_and_save, load_key


@click.group()
@click.version_option(__version__, prog_name="pycryptor")
@click.option("--lang", type=click.Choice(["ko", "en"]), default="ko", help="Language / 언어")
@click.pass_context
def main(ctx, lang):
    """PyCryptor - CLI 암복호화 도구 | CLI Encryption Tool"""
    ctx.ensure_object(dict)
    ctx.obj["lang"] = lang
    i18n.set_lang(lang)
    click.echo(f"\n  PyCryptor v{__version__}")
    click.echo(f"  {'─' * 40}\n")


@main.command("enc")
@click.option("-a", "--algorithm", type=click.Choice(list(ALGORITHMS.keys())), default="fernet", help=i18n.t("help_algorithm"))
@click.option("-k", "--key", "keyfile", type=click.Path(), default=None, help=i18n.t("help_key"))
@click.option("-o", "--output", type=click.Path(), default=None, help=i18n.t("help_output"))
@click.option("-p", "--password", is_flag=True, default=False, help="Use password for AES")
@click.argument("input_file", required=False, type=click.Path(exists=True))
@click.pass_context
def encrypt_cmd(ctx, algorithm, keyfile, output, password, input_file):
    """텍스트/파일 암호화 | Encrypt text/file"""
    key = _load_or_prompt_key(keyfile, algorithm)
    pw = None

    if algorithm == "aes":
        if password:
            pw = getpass.getpass("Password: " if ctx.obj["lang"] == "en" else "비밀번호: ")
        else:
            click.echo("AES requires --password flag" if ctx.obj["lang"] == "en" else "AES는 --password 플래그가 필요합니다")
            return

    if input_file:
        out = output or (input_file + ".enc")
        encrypt_file(input_file, out, algorithm, key=key, password=pw)
        click.echo(f"{i18n.t('success_encrypt')}: {input_file} -> {out}")
    else:
        text = click.prompt(i18n.t("input_text"))
        result = encrypt(text.encode(), algorithm, key=key, password=pw)
        click.echo(f"\n{i18n.t('success_encrypt')}:")
        click.echo(result.decode(errors="replace") if algorithm == "base64" else result.hex())


@main.command("dec")
@click.option("-a", "--algorithm", type=click.Choice(list(ALGORITHMS.keys())), default="fernet", help=i18n.t("help_algorithm"))
@click.option("-k", "--key", "keyfile", type=click.Path(), default=None, help=i18n.t("help_key"))
@click.option("-o", "--output", type=click.Path(), default=None, help=i18n.t("help_output"))
@click.option("-p", "--password", is_flag=True, default=False, help="Use password for AES")
@click.argument("input_file", required=False, type=click.Path(exists=True))
@click.pass_context
def decrypt_cmd(ctx, algorithm, keyfile, output, password, input_file):
    """텍스트/파일 복호화 | Decrypt text/file"""
    key = _load_or_prompt_key(keyfile, algorithm)
    pw = None

    if algorithm == "aes":
        if password:
            pw = getpass.getpass("Password: " if ctx.obj["lang"] == "en" else "비밀번호: ")
        else:
            click.echo("AES requires --password flag" if ctx.obj["lang"] == "en" else "AES는 --password 플래그가 필요합니다")
            return

    if input_file:
        out = output or (input_file.rsplit(".enc", 1)[0] if input_file.endswith(".enc") else input_file + ".dec")
        try:
            decrypt_file(input_file, out, algorithm, key=key, password=pw)
            click.echo(f"{i18n.t('success_decrypt')}: {input_file} -> {out}")
        except Exception:
            click.echo(i18n.t("error_decrypt_failed"), err=True)
            sys.exit(1)
    else:
        cipher_text = click.prompt("Cipher text" if ctx.obj["lang"] == "en" else "암호문")
        try:
            if algorithm == "base64":
                raw = cipher_text.encode()
            else:
                raw = bytes.fromhex(cipher_text)
            result = decrypt(raw, algorithm, key=key, password=pw)
            click.echo(f"\n{i18n.t('output_text')}: {result.decode()}")
        except Exception:
            click.echo(i18n.t("error_decrypt_failed"), err=True)
            sys.exit(1)


@main.command("keygen")
@click.option("-a", "--algorithm", type=click.Choice(list(ALGORITHMS.keys())), default="fernet")
@click.option("-o", "--output", type=click.Path(), default=None, help=i18n.t("help_output"))
@click.pass_context
def keygen_cmd(ctx, algorithm, output):
    """암호화 키 생성 | Generate encryption key"""
    if algorithm not in ("fernet", "aes"):
        click.echo(f"Keygen only supports fernet, aes" if ctx.obj["lang"] == "en" else f"키 생성은 fernet, aes만 지원합니다")
        return
    out = output or f"{algorithm}.key"
    generate_and_save(algorithm, out)
    click.echo(f"{i18n.t('success_keygen')}: {out}")
    click.echo(f"  Algorithm: {algorithm}")
    if algorithm == "fernet":
        key = load_key(out)
        click.echo(f"  Key: {key.decode()}")


@main.command("algos")
@click.pass_context
def algos_cmd(ctx):
    """사용 가능한 알고리즘 목록 | List available algorithms"""
    click.echo("  Algorithm   | Description" if ctx.obj["lang"] == "en" else "  알고리즘    | 설명")
    click.echo(f"  {'─' * 45}")
    click.echo("  fernet      | Symmetric (key-based)       | 대칭키 기반")
    click.echo("  aes         | AES-256-CBC (password)      | 비밀번호 기반")
    click.echo("  base64      | Base64 encoding (no crypto) | 인코딩 (암호화 아님)")


def _load_or_prompt_key(keyfile, algorithm):
    if algorithm == "base64":
        return None
    if keyfile:
        return load_key(keyfile)
    if algorithm == "fernet":
        click.echo("Warning: generating ephemeral key (use keygen for persistence)" if i18n.lang == "en" else "경고: 임시 키 사용 (영구 키는 keygen 사용)")
        from .crypto import FernetCrypto
        return FernetCrypto.generate_key()
    return None


if __name__ == "__main__":
    main()
