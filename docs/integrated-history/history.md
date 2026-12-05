# PyCryptor · Integrated development history

## ko
### E01 · 모바일 개발에서 CLI로
README는 Termux 위 Ubuntu에서 opencode와 협업했다고 기록한다. 이는 당시 문서의 주장으로, 작업자의 개별 기여를 독립적으로 확정하지 않는다. Python 패키지와 Click CLI는 텍스트와 파일 작업을 터미널에 모으려는 설계였다.
### E02 · 개발 순서
2026-07-13 UTC의 main 이력 8개 커밋: 9eb29ca 패키지 초기화, 0884418 한영 메시지, 6182e3b 암복호화 코어, 7a82907 키 관리, d5080c7 CLI, 5fff63b 첫 README, 9ca167a MIT 라이선스, afbe49e README 확장. 부모 관계는 선형이며 원본 기준점은 afbe49e763b080d0e5ca1b94346212d65ee81f11이다.
### E03 · 기술과 사용성
crypto.py는 Fernet, 비밀번호 기반 AES-CBC, Base64 변환을 구분한다. Base64는 암호화가 아니며 AES-CBC 경로는 인증된 암호화로 간주할 수 없다. cli.py의 enc, dec, keygen, algos와 i18n.py는 한영 CLI를 제공한다. 키 관리와 파일 보호는 별도 요구사항이며 알고리즘 이름만으로 안전성을 보증하지 않는다.
### E04 · 검증과 한계
고정 원본의 Python 모듈 5개를 GitHub API로 읽고 Git blob SHA를 대조한 로컬 미러에서 시험 11개 중 8개 통과, 3개 실패를 관찰했다. 파일 왕복, 텍스트 왕복, 도움말, 한영 출력, 잘못된 키 거부와 POSIX 키 권한은 통과했다. 비밀번호 누락의 종료 코드, 기존 출력 보존, 키의 콘솔 비노출은 실패했다. 실제 키를 기록하지 않았다. 전체 설치 빌드, 독립 보안 감사, 운영 배포는 완료되지 않았다.
### E05 · 교훈과 개선 방향
원본 동작은 그대로 보존한다. 안전한 출력 정책, 비밀정보 비노출, 인증된 암호화와 명확한 실패 처리를 별도 검토해야 한다. 문서만 세 언어로 확장하며 제품 CLI 자체는 한영이다. 이 기록은 검증된 범위의 개발 서사이지 보안 인증이나 성능 보증이 아니다.

## en
### E01 · From mobile development to a CLI
The README records collaboration with opencode in Ubuntu on Termux. This is a contemporary documentation claim, not independent attribution of individual contributions. The Python package and Click CLI bring text and file operations into the terminal.
### E02 · Development sequence
The main history on 2026-07-13 UTC has 8 commits: 9eb29ca package initialization, 0884418 Korean and English messages, 6182e3b crypto core, 7a82907 key management, d5080c7 CLI, 5fff63b first README, 9ca167a MIT license, afbe49e expanded README. The parent chain is linear; the source cutoff is afbe49e763b080d0e5ca1b94346212d65ee81f11.
### E03 · Technology and usability
crypto.py distinguishes Fernet, password-based AES-CBC and Base64 conversion. Base64 is not encryption and the AES-CBC path cannot be regarded as authenticated encryption. The enc, dec, keygen and algos commands in cli.py and i18n.py provide a Korean and English CLI. Key management and file protection are separate requirements; algorithm names do not guarantee safety.
### E04 · Verification and limitations
On a local mirror of 5 Python modules read through the GitHub API and checked against Git blob SHAs, 8 of 11 tests passed and 3 failed. File and text round trips, help, bilingual output, wrong-key rejection and POSIX key permissions passed. Missing-password exit status, preservation of existing output, and non-disclosure of keys in the console failed. No actual key was recorded. Full installation build, independent security audit and production deployment remain incomplete.
### E05 · Lessons and direction
Preserve original behavior. Safe output policies, non-disclosure of secrets, authenticated encryption and clear failure handling require separate review. Only the documentation expands to three languages; the CLI itself remains Korean and English. This is a development narrative of verified scope, not security certification or a performance guarantee.

## ja
### E01 · モバイル開発からCLIへ
READMEにはTermux上のUbuntuでopencodeと協力した記録がある。当時の文書による記述であり、個別の貢献を独立して確定するものではない。PythonパッケージとClick CLIはテキストとファイルの操作を端末に集約する設計である。
### E02 · 開発の順序
2026-07-13 UTCのmain履歴は8コミットである。9eb29ca パッケージ初期化、0884418 韓英メッセージ、6182e3b 暗復号コア、7a82907 鍵管理、d5080c7 CLI、5fff63b 最初のREADME、9ca167a MITライセンス、afbe49e README拡張。親の連鎖は線形で、原本の基準点はafbe49e763b080d0e5ca1b94346212d65ee81f11である。
### E03 · 技術と使いやすさ
crypto.pyはFernet、パスワードによるAES-CBC、Base64変換を区別する。Base64は暗号化ではなく、AES-CBCの経路を認証付き暗号化と見なすことはできない。cli.pyのenc、dec、keygen、algosとi18n.pyは韓英CLIを提供する。鍵管理とファイル保護は別の要件であり、アルゴリズム名だけで安全性を保証しない。
### E04 · 検証と限界
GitHub APIで取得しGit blob SHAを照合した原本のPythonモジュール5個のローカルミラーで、11試験中8件が成功し3件が失敗した。ファイルとテキストの往復、ヘルプ、韓英出力、誤った鍵の拒否、POSIXの鍵権限は成功した。パスワード未指定時の終了コード、既存出力の保護、コンソールへの鍵非表示は失敗した。実際の鍵は記録していない。完全なインストールビルド、独立したセキュリティ監査、本番配備は未完了である。
### E05 · 教訓と改善方針
原本の動作を維持する。安全な出力方針、秘密の非開示、認証付き暗号化、明確な失敗処理は別途検討が必要である。文書のみを三言語に拡張し、CLI自体は韓英のままである。この記録は検証範囲の開発記録であり、セキュリティ認証や性能保証ではない。
