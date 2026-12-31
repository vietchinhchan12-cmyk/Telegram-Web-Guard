"""Offline Chromium integration test. No real site or account is contacted."""
from pathlib import Path
import tempfile, shutil
from playwright.sync_api import sync_playwright, Error
ext = str(Path(__file__).resolve().parent)
with tempfile.TemporaryDirectory() as profile, sync_playwright() as p:
    context = p.chromium.launch_persistent_context(profile, executable_path=shutil.which('chromium'),
        headless=True, ignore_default_args=['--disable-extensions'], args=['--disable-extensions-except='+ext,'--load-extension='+ext,
        '--no-proxy-server','--host-resolver-rules=MAP * ~NOTFOUND'])
    page = context.pages[0]
    page.set_default_timeout(4000)
    page.wait_for_timeout(1000)
    for url in ['https://example.com/', 'https://web.telegram.org.example.invalid/',
                'https://fake.web.telegram.org/', 'https://web.telegram.org:8443/',
                'http://example.com/', 'https://t.me/', 'https://web.telegram.org/k/',
                'https://web.telegram.org/a/']:
        try:
            page.goto(url)
            raise AssertionError('Unexpected network response')
        except Error as error:
            code = str(error).splitlines()[0]
            print(code)
            assert ('ERR_NAME_NOT_RESOLVED' if url.startswith('https://web.telegram.org/')
                    else 'ERR_BLOCKED_BY_CLIENT') in code
    context.close()
