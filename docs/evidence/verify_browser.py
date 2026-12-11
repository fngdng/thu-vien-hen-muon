"""Exercise a clean local demo and capture screenshots using Playwright and Edge."""

import os
from pathlib import Path
from secrets import token_urlsafe
import socket
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep
from urllib.request import urlopen

from playwright.sync_api import expect, sync_playwright


EVIDENCE = Path(__file__).resolve().parent
ROOT = EVIDENCE.parents[1]


def available_port():
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        return listener.getsockname()[1]


def wait_for_server(url, process):
    deadline = monotonic() + 15
    while monotonic() < deadline and process.poll() is None:
        try:
            with urlopen(url, timeout=1) as response:
                if response.status == 200:
                    return
        except OSError:
            sleep(0.2)
    raise RuntimeError("The demo server did not start.")


def tab_to(page, locator):
    for _ in range(20):
        if locator.evaluate("(element) => element === document.activeElement"):
            return
        page.keyboard.press("Tab")
    raise AssertionError(f"No keyboard focus for {locator}")


def sign_in(page, account, password):
    page.get_by_label("Tên đăng nhập").fill(account)
    page.get_by_label("Mật khẩu").fill(password)
    page.get_by_role("button", name="Đăng nhập").click()


def exercise(browser, base, password):
    desktop = browser.new_page(viewport={"width": 1280, "height": 900})
    desktop_errors = []
    desktop.on("pageerror", lambda error: desktop_errors.append(str(error)))
    desktop.goto(base)
    expect(desktop.get_by_role("heading", name="Danh mục sách")).to_be_visible()
    expect(desktop.locator(".book-card")).to_have_count(6)
    assert desktop.locator(".hero").evaluate("(element) => getComputedStyle(element).display") == "grid"
    desktop.screenshot(path=EVIDENCE / "catalog.png", full_page=True)

    reader = browser.new_page(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    reader.goto(base)
    assert reader.evaluate("document.documentElement.scrollWidth === innerWidth")
    reader.keyboard.press("Tab")
    expect(reader.get_by_role("link", name="Đến nội dung chính")).to_be_focused()
    reader.keyboard.press("Enter")
    expect(reader.locator("main")).to_be_focused()
    search = reader.get_by_role("searchbox")
    tab_to(reader, search)
    reader.keyboard.type("thiet ke web")
    reader.keyboard.press("Enter")
    title = "Thiết kế web từng bước"
    result = reader.get_by_role("link", name=title)
    expect(result).to_be_visible()
    tab_to(reader, result)
    reader.keyboard.press("Enter")
    tab_to(reader, reader.get_by_role("link", name="Đăng nhập để giữ sách"))
    reader.keyboard.press("Enter")
    username = reader.get_by_label("Tên đăng nhập")
    tab_to(reader, username)
    reader.keyboard.type("sinhvien")
    reader.keyboard.press("Tab")
    expect(reader.get_by_label("Mật khẩu")).to_be_focused()
    reader.keyboard.type(password)
    reader.keyboard.press("Enter")
    expect(reader.get_by_role("heading", name=title)).to_be_visible()
    tab_to(reader, reader.get_by_role("button", name="Giữ một bản"))
    reader.keyboard.press("Enter")
    expect(reader.get_by_role("status")).to_contain_text("Đã giữ sách")
    receipt = reader.url
    code = reader.get_by_role("heading", level=1).inner_text()
    assert len(code) == 12
    reader.screenshot(path=EVIDENCE / "mobile-receipt.png", full_page=True)
    reader.reload()
    expect(reader.get_by_role("heading", name=code)).to_be_visible()
    assert reader.evaluate("document.documentElement.scrollWidth === innerWidth")

    second = browser.new_page()
    second.goto(f"{base}/dang-nhap/")
    sign_in(second, "sinhvien2", password)
    response = second.goto(receipt)
    assert response.status == 404
    expect(second.get_by_role("heading", name="Không tìm thấy trang")).to_be_visible()
    second.goto(f"{base}/sach/thiet-ke-web-tung-buoc/")
    expect(second.get_by_text("Hết bản khả dụng")).to_be_visible()
    expect(second.get_by_role("button", name="Giữ một bản")).to_have_count(0)
    second.screenshot(path=EVIDENCE / "unavailable.png")

    desktop.goto(f"{base}/dang-nhap/")
    sign_in(desktop, "thuthu", password)
    desktop.get_by_role("searchbox").fill(code)
    desktop.get_by_role("button", name="Tìm lượt").click()
    expect(desktop.get_by_text(code, exact=True)).to_be_visible()
    desktop.get_by_role("button", name=f"Giao sách lượt {code}").click()
    expect(desktop.get_by_role("status")).to_contain_text("Đã xác nhận giao sách")
    expect(desktop.get_by_text("Hạn trả", exact=False)).to_be_visible()
    desktop.screenshot(path=EVIDENCE / "desk-handover.png")
    reader.reload()
    expect(reader.get_by_text("Đang mượn")).to_be_visible()

    desktop.get_by_role("button", name=f"Nhận trả lượt {code}").click()
    expect(desktop.get_by_role("status")).to_contain_text("Đã xác nhận nhận trả sách")
    reader.reload()
    expect(reader.get_by_text("Đã trả")).to_be_visible()
    second.reload()
    expect(second.get_by_text("Còn 1/1 bản")).to_be_visible()
    assert not desktop_errors, desktop_errors


def main():
    with TemporaryDirectory(prefix="henmuon-browser-") as temp:
        password = token_urlsafe(18)
        env = dict(
            os.environ, LIBRARY_DEMO="1", LIBRARY_DEBUG="0", PYTHONUTF8="1",
            LIBRARY_DB_PATH=str(Path(temp) / "playwright.sqlite3"),
            LIBRARY_DEMO_PASSWORD=password,
        )
        command = [sys.executable, "manage.py"]
        subprocess.run([*command, "migrate", "--noinput"], cwd=ROOT, env=env, check=True)
        subprocess.run([*command, "seed_demo"], cwd=ROOT, env=env, check=True)
        port = str(available_port())
        server = subprocess.Popen([*command, "serve_demo", "--port", port], cwd=ROOT, env=env)
        try:
            base = f"http://127.0.0.1:{port}"
            wait_for_server(base, server)
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(channel="msedge")
                try:
                    exercise(browser, base, password)
                    print(f"Edge {browser.version}: catalogue, keyboard, permissions and lending PASS.")
                finally:
                    browser.close()
        finally:
            server.terminate()
            server.wait(timeout=10)


if __name__ == "__main__":
    main()
