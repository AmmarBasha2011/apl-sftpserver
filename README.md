Last updated: 2026-12-05

# مكتبة sftpserver للغة APL

مكتبة sftpserver للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sftpserver`.

## التثبيت

```
عمار مكتبة تحميل sftpserver
```

أو من داخل مشروعك:

```apl
استورد sftpserver
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sftpserver`، فلازم تكون متسطبة:

```
pip install sftpserver
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 22، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سفتبسيرفير_بدء_سيرفير` | `sftpserver.start_server` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير` | `sftpserver.stub_sftp.StubSFTPServer` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_احذف` | `sftpserver.stub_sftp.StubSFTPServer.remove` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_افتح` | `sftpserver.stub_sftp.StubSFTPServer.open` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_تشاتر` | `sftpserver.stub_sftp.StubSFTPServer.chattr` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_حالة` | `sftpserver.stub_sftp.StubSFTPServer.stat` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_رمدير` | `sftpserver.stub_sftp.StubSFTPServer.rmdir` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_ريدلينك` | `sftpserver.stub_sftp.StubSFTPServer.readlink` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_رينام` | `sftpserver.stub_sftp.StubSFTPServer.rename` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_سيملينك` | `sftpserver.stub_sftp.StubSFTPServer.symlink` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_قائمة_فولدير` | `sftpserver.stub_sftp.StubSFTPServer.list_folder` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_لستات` | `sftpserver.stub_sftp.StubSFTPServer.lstat` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_مكدير` | `sftpserver.stub_sftp.StubSFTPServer.mkdir` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_هاندل` | `sftpserver.stub_sftp.StubSFTPHandle` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_هاندل_تشاتر` | `sftpserver.stub_sftp.StubSFTPHandle.chattr` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_هاندل_حالة` | `sftpserver.stub_sftp.StubSFTPHandle.stat` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_سيرفير` | `sftpserver.stub_sftp.StubServer` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_سيرفير_تشيك_اوث_باسورد` | `sftpserver.stub_sftp.StubServer.check_auth_password` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_سيرفير_تشيك_اوث_بوبليكي` | `sftpserver.stub_sftp.StubServer.check_auth_publickey` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_سيرفير_تشيك_تشانيل_ريكويست` | `sftpserver.stub_sftp.StubServer.check_channel_request` | دالة |
| `سفتبسيرفير_ستوب_سفتب_ستوب_سيرفير_جلب_الويد_اوثس` | `sftpserver.stub_sftp.StubServer.get_allowed_auths` | دالة |
| `سفتبسيرفير_مين` | `sftpserver.main` | دالة |
| `سفتبسيرفير_HOST` | `sftpserver.HOST` | ثابت |
| `سفتبسيرفير_PORT` | `sftpserver.PORT` | ثابت |
| `سفتبسيرفير_باكلوج` | `sftpserver.BACKLOG` | ثابت |
| `سفتبسيرفير_ستوب_سفتب_AUTH_سوكسيسفول` | `sftpserver.stub_sftp.AUTH_SUCCESSFUL` | ثابت |
| `سفتبسيرفير_ستوب_سفتب_OPEN_سوكسيديد` | `sftpserver.stub_sftp.OPEN_SUCCEEDED` | ثابت |
| `سفتبسيرفير_ستوب_سفتب_SFTP_OK` | `sftpserver.stub_sftp.SFTP_OK` | ثابت |
| `سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_ROOT` | `sftpserver.stub_sftp.StubSFTPServer.ROOT` | ثابت |
