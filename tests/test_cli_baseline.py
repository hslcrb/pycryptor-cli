"""Local baseline checks. Uses synthetic files only; never logs keys or plaintext."""
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from click.testing import CliRunner
from pycryptor.cli import main
from pycryptor.crypto import FernetCrypto
from pycryptor.keygen import save_key


class Baseline(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.p = Path(self.tmp.name)
        self.runner = CliRunner()
        self.data = b"synthetic fixture\x00\xff"
        self.src = self.p / "input.bin"
        self.src.write_bytes(self.data)
        self.key = self.p / "test.key"
        save_key(FernetCrypto.generate_key(), str(self.key))

    def invoke(self, *args, input=None):
        return self.runner.invoke(main, list(args), input=input)

    def test_help_and_version(self):
        r = self.invoke("--help")
        self.assertEqual(r.exit_code, 0)
        for name in ("enc", "dec", "keygen", "algos"):
            self.assertIn(name, r.output)
        self.assertIn("1.0.0", self.invoke("--version").output)

    def test_languages(self):
        for lang, text in (("ko", "알고리즘"), ("en", "Algorithm")):
            r = self.invoke("--lang", lang, "algos")
            self.assertEqual(r.exit_code, 0)
            self.assertIn(text, r.output)
            self.assertIn("Base64", r.output)

    def roundtrip(self, algorithm, options):
        encrypted, restored = self.p / "encoded", self.p / "restored"
        with patch("pycryptor.cli.getpass.getpass", return_value="fixture-password"):
            enc = self.invoke("--lang", "en", "enc", "-a", algorithm, *options, str(self.src), "-o", str(encrypted))
            self.assertEqual(enc.exit_code, 0)
            dec = self.invoke("--lang", "en", "dec", "-a", algorithm, *options, str(encrypted), "-o", str(restored))
            self.assertEqual(dec.exit_code, 0)
        self.assertTrue(restored.read_bytes() == self.data)
        self.assertTrue(self.src.read_bytes() == self.data)

    def test_fernet_file(self):
        self.roundtrip("fernet", ["-k", str(self.key)])

    def test_aes_file(self):
        self.roundtrip("aes", ["--password"])

    def test_base64_file(self):
        self.roundtrip("base64", [])

    def test_text(self):
        enc = self.invoke("--lang", "en", "enc", "-k", str(self.key), input="fixture\n")
        self.assertEqual(enc.exit_code, 0)
        encoded = enc.output.strip().splitlines()[-1]
        dec = self.invoke("--lang", "en", "dec", "-k", str(self.key), input=encoded + "\n")
        self.assertEqual(dec.exit_code, 0)
        self.assertIn("Decrypted text: fixture", dec.output)

    def test_wrong_key_fails_without_output(self):
        enc = self.p / "encrypted"
        self.assertEqual(self.invoke("enc", "-k", str(self.key), str(self.src), "-o", str(enc)).exit_code, 0)
        other = self.p / "other.key"
        save_key(FernetCrypto.generate_key(), str(other))
        dest = self.p / "dest"
        r = self.invoke("--lang", "en", "dec", "-k", str(other), str(enc), "-o", str(dest))
        self.assertEqual(r.exit_code, 1)
        self.assertIn("Decryption failed", r.output)
        self.assertFalse(dest.exists())

    @unittest.skipUnless(os.name == "posix", "POSIX mode only")
    def test_key_permissions(self):
        self.assertEqual(self.key.stat().st_mode & 0o777, 0o600)

    def test_missing_password_nonzero(self):
        r = self.invoke("--lang", "en", "enc", "-a", "aes", str(self.src))
        self.assertNotEqual(r.exit_code, 0, "missing password flag returned success")

    def test_no_key_echo(self):
        dest = self.p / "generated.key"
        r = self.invoke("keygen", "-o", str(dest))
        self.assertEqual(r.exit_code, 0)
        self.assertFalse(dest.read_text() in r.output, "key material appeared in CLI output")

    def test_no_implicit_overwrite(self):
        dest = self.p / "existing"
        dest.write_bytes(b"sentinel")
        self.invoke("enc", "-a", "base64", str(self.src), "-o", str(dest))
        self.assertTrue(dest.read_bytes() == b"sentinel", "existing output was replaced")


if __name__ == "__main__":
    unittest.main(verbosity=2)
