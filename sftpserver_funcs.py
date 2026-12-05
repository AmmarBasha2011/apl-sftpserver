"""مولّد تلقائياً — مكتبة sftpserver لـ APL.

مكتبة sftpserver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sftpserver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SFTPSERVER_FUNCS = {
    "سفتبسيرفير_بدء_سيرفير": "sftpserver.start_server",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير": "sftpserver.stub_sftp.StubSFTPServer",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_احذف": "sftpserver.stub_sftp.StubSFTPServer.remove",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_افتح": "sftpserver.stub_sftp.StubSFTPServer.open",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_تشاتر": "sftpserver.stub_sftp.StubSFTPServer.chattr",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_حالة": "sftpserver.stub_sftp.StubSFTPServer.stat",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_رمدير": "sftpserver.stub_sftp.StubSFTPServer.rmdir",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_ريدلينك": "sftpserver.stub_sftp.StubSFTPServer.readlink",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_رينام": "sftpserver.stub_sftp.StubSFTPServer.rename",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_سيملينك": "sftpserver.stub_sftp.StubSFTPServer.symlink",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_قائمة_فولدير": "sftpserver.stub_sftp.StubSFTPServer.list_folder",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_لستات": "sftpserver.stub_sftp.StubSFTPServer.lstat",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_مكدير": "sftpserver.stub_sftp.StubSFTPServer.mkdir",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_هاندل": "sftpserver.stub_sftp.StubSFTPHandle",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_هاندل_تشاتر": "sftpserver.stub_sftp.StubSFTPHandle.chattr",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_هاندل_حالة": "sftpserver.stub_sftp.StubSFTPHandle.stat",
    "سفتبسيرفير_ستوب_سفتب_ستوب_سيرفير": "sftpserver.stub_sftp.StubServer",
    "سفتبسيرفير_ستوب_سفتب_ستوب_سيرفير_تشيك_اوث_باسورد": "sftpserver.stub_sftp.StubServer.check_auth_password",
    "سفتبسيرفير_ستوب_سفتب_ستوب_سيرفير_تشيك_اوث_بوبليكي": "sftpserver.stub_sftp.StubServer.check_auth_publickey",
    "سفتبسيرفير_ستوب_سفتب_ستوب_سيرفير_تشيك_تشانيل_ريكويست": "sftpserver.stub_sftp.StubServer.check_channel_request",
    "سفتبسيرفير_ستوب_سفتب_ستوب_سيرفير_جلب_الويد_اوثس": "sftpserver.stub_sftp.StubServer.get_allowed_auths",
    "سفتبسيرفير_مين": "sftpserver.main",
}

SFTPSERVER_CONSTS = {
    "سفتبسيرفير_HOST": "sftpserver.HOST",
    "سفتبسيرفير_PORT": "sftpserver.PORT",
    "سفتبسيرفير_باكلوج": "sftpserver.BACKLOG",
    "سفتبسيرفير_ستوب_سفتب_AUTH_سوكسيسفول": "sftpserver.stub_sftp.AUTH_SUCCESSFUL",
    "سفتبسيرفير_ستوب_سفتب_OPEN_سوكسيديد": "sftpserver.stub_sftp.OPEN_SUCCEEDED",
    "سفتبسيرفير_ستوب_سفتب_SFTP_OK": "sftpserver.stub_sftp.SFTP_OK",
    "سفتبسيرفير_ستوب_سفتب_ستوب_SFTP_سيرفير_ROOT": "sftpserver.stub_sftp.StubSFTPServer.ROOT",
}

IMPORT_MODULES = ['sftpserver', 'sftpserver.stub_sftp']
IMPORT_CHECK = r"(?<![\w.])(?:sftpserver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SFTPSERVER_HELP = [
    "# sftpserver - مكتبة sftpserver للغة APL",
]

_SFTPSERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sftpserver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SFTPSERVER_CONSTS:
        return SFTPSERVER_CONSTS[word]
    if word in SFTPSERVER_FUNCS:
        return SFTPSERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SFTPSERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SFTPSERVER_TOKEN.sub(_sftpserver_replace, text)
