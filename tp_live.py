"""A private TunerPro to check a definition in, without touching the screen, the mouse or the keyboard.

usage: tp_live.py start <definition.xdf> <rom.bin>   start TunerPro on copies of the two files
       tp_live.py windows                           top-level windows of that TunerPro
       tp_live.py children <window>                 the controls inside a window
       tp_live.py tree                              the parameter tree
       tp_live.py open <item title>                 open an item's editor (as a double click does)
       tp_live.py shot <out.png> [<window>]         a picture of a window (default: the main window)
       tp_live.py view <item title> <out.png> [<w> <h>]   open an item, take its picture, close it again
       tp_live.py move <window> <x> <y> <w> <h>     place a window (client coordinates of its parent)
       tp_live.py click <window> <x> <y> [double]   a mouse click at a point of a window
       tp_live.py text <window> <text>              put text in an edit box
       tp_live.py keys <window> <keys>              type into a window: text, with {ENTER} {TAB} {ESC} {DOWN} {UP} {LEFT} {RIGHT} {DEL} {F2}
       tp_live.py menu                              the menu bar, with the command id of each entry
       tp_live.py command <id> [<window>]           run a menu command
       tp_live.py close <window>                    close a window
       tp_live.py stop                              end that TunerPro

TunerPro runs on a desktop of its own that is never shown (a Windows "desktop" object), with its
own settings folder, so nothing appears on the screen or in the task bar, the TunerPro the user
has open is left alone, and everything is done by posting window messages, never by moving the
real pointer or pressing real keys. The copies and the settings are in build/live. A <window> is
a handle in hex as the listings print it, or part of a window title.
"""
import ctypes
import json
import os
import shutil
import sys
import time

import win32con
import win32gui
import win32process
import win32service

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = r"C:\Program Files (x86)\TunerPro Free v6\TunerPro.exe"
WORK = os.path.join(HERE, "build", "live")
STATE = os.path.join(WORK, "state.json")
DESKTOP = "tp-live"
KEYS = {"ENTER": 0x0D, "TAB": 0x09, "ESC": 0x1B, "DOWN": 0x28, "UP": 0x26, "LEFT": 0x25, "RIGHT": 0x27, "DEL": 0x2E, "F2": 0x71, "HOME": 0x24, "END": 0x23}


def user_settings():
    documents = ctypes.create_unicode_buffer(260)
    ctypes.windll.shell32.SHGetFolderPathW(None, 5, None, 0, documents)   # CSIDL_PERSONAL
    return os.path.join(documents.value, "TunerPro Files", "TunerProSettingsFree.json")


def start(xdf, rom):
    # The desktop first: a thread can only move to another desktop while it has no windows.
    desktop = win32service.CreateDesktop(DESKTOP, 0, win32con.MAXIMUM_ALLOWED, None)
    desktop.SetThreadDesktop()
    os.makedirs(os.path.join(WORK, "settings"), exist_ok=True)
    xdf_copy, rom_copy = os.path.join(WORK, os.path.basename(xdf)), os.path.join(WORK, os.path.basename(rom))
    shutil.copyfile(xdf, xdf_copy)
    shutil.copyfile(rom, rom_copy)
    with open(user_settings(), "rb") as f:
        settings = json.loads(f.read().decode("utf-8-sig"))
    settings["paths"].update(lastBinPath=rom_copy, lastBinTitle=os.path.basename(rom_copy), lastXDFPath=xdf_copy, lastXDFTitle=os.path.basename(xdf_copy))
    settings["preferences"].update(loadLastBinAtStartup=True, loadLastXDF=True, parseLastDefinition=True, detectHWAtStartup=False, loadLastWorkspace=False, enableLogging=False)
    settings["checkUpdatesAtStartup"] = False
    settings["sounds"]["enabled"] = False
    settings["recentBins"], settings["recentXDFs"] = [rom_copy] + [""] * 7, [xdf_copy] + [""] * 7
    settings["windows"]["mainWindow"].update(showCmd=1, normalPosition={"left": 0, "top": 0, "right": 1700, "bottom": 1000})
    with open(os.path.join(WORK, "settings", "TunerProSettingsFree.json"), "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2)

    info = win32process.STARTUPINFO()
    info.lpDesktop = DESKTOP
    command = f'"{EXE}" -multiinstance -settingsdir "{os.path.join(WORK, "settings")}"'
    _, _, pid, _ = win32process.CreateProcess(None, command, None, None, False, 0, None, WORK, info)
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump({"pid": pid, "xdf": xdf_copy, "rom": rom_copy}, f)
    for _ in range(60):
        time.sleep(0.5)
        if any(win32gui.GetClassName(h) == "TUNERPRO" for h in top_windows(pid)):
            break
    time.sleep(2)
    print(f"started, process {pid}")
    list_windows(pid)


def attach():
    """Join the hidden desktop; returns the process id of the TunerPro on it."""
    with open(STATE, encoding="utf-8") as f:
        pid = json.load(f)["pid"]
    desktop = win32service.OpenDesktop(DESKTOP, 0, False, win32con.MAXIMUM_ALLOWED)
    desktop.SetThreadDesktop()
    attach.desktop = desktop   # keep the handle for the life of the script
    return pid


def top_windows(pid):
    found = []

    def each(hwnd, _):
        if win32process.GetWindowThreadProcessId(hwnd)[1] == pid:
            found.append(hwnd)
        return True

    win32gui.EnumWindows(each, None)
    return found


def describe(hwnd):
    left, top, right, bottom = win32gui.GetWindowRect(hwnd)
    shown = "shown" if win32gui.IsWindowVisible(hwnd) else "hidden"
    return f"{hwnd:08X} {win32gui.GetClassName(hwnd):<22} {shown:<6} {right - left}x{bottom - top}+{left}+{top}  {win32gui.GetWindowText(hwnd)!r}"


def list_windows(pid):
    for hwnd in top_windows(pid):
        if win32gui.IsWindowVisible(hwnd):
            print(describe(hwnd))


def descendants(hwnd):
    found = []

    def each(child, _):
        found.append(child)
        return True

    try:
        win32gui.EnumChildWindows(hwnd, each, None)
    except win32gui.error:
        pass
    return found


def find(pid, what):
    """A window by its handle in hex, or the first shown window (top level, then any depth) whose title holds the text."""
    try:
        hwnd = int(what, 16)
        if win32gui.IsWindow(hwnd):
            return hwnd
    except ValueError:
        pass
    tops = top_windows(pid)
    everything = tops + [c for t in tops for c in descendants(t)]
    for hwnd in everything:
        if win32gui.IsWindowVisible(hwnd) and what.lower() in win32gui.GetWindowText(hwnd).lower():
            return hwnd
    sys.exit(f"no window like {what!r}")


def main_window(pid):
    return next(h for h in top_windows(pid) if win32gui.GetClassName(h) == "TUNERPRO")


def shot(hwnd, path):
    import win32ui   # creates a window of its own, so only once the thread is on the hidden desktop
    left, top, right, bottom = win32gui.GetWindowRect(hwnd)
    width, height = max(right - left, 1), max(bottom - top, 1)
    window_dc = win32gui.GetWindowDC(hwnd)
    source = win32ui.CreateDCFromHandle(window_dc)
    memory = source.CreateCompatibleDC()
    bitmap = win32ui.CreateBitmap()
    bitmap.CreateCompatibleBitmap(source, width, height)
    memory.SelectObject(bitmap)
    ok = ctypes.windll.user32.PrintWindow(hwnd, memory.GetSafeHdc(), 0)
    from PIL import Image
    info = bitmap.GetInfo()
    image = Image.frombuffer("RGB", (info["bmWidth"], info["bmHeight"]), bitmap.GetBitmapBits(True), "raw", "BGRX", 0, 1)
    image.save(path)
    win32gui.DeleteObject(bitmap.GetHandle())
    memory.DeleteDC()
    source.DeleteDC()
    win32gui.ReleaseDC(hwnd, window_dc)
    print(f"{path}: {width}x{height}, PrintWindow {'ok' if ok else 'failed'}")


def tree_control(pid):
    from pywinauto.controls.common_controls import TreeViewWrapper
    hwnd = next(c for c in descendants(main_window(pid)) if win32gui.GetClassName(c) == "SysTreeView32")
    return TreeViewWrapper(hwnd)


def tree_item(pid, title):
    for root in tree_control(pid).roots():
        for item in root.children():
            if item.text() == title:
                return item
            for deeper in item.children():
                if deeper.text() == title:
                    return deeper
    sys.exit(f"no item titled {title!r}")


def editors(pid):
    """The item editors that are open: the children of the workspace."""
    workspace = next(c for c in descendants(main_window(pid)) if win32gui.GetClassName(c) == "MDIClient")
    return [c for c in descendants(workspace) if win32gui.GetParent(c) == workspace]


def open_item(pid, title):
    """Open an item as a double click on it in the tree does; returns its editor window."""
    before = set(editors(pid))
    item = tree_item(pid, title)
    item.ensure_visible()
    time.sleep(0.2)
    box = item.client_rect()
    post_click(tree_control(pid).handle, box.left + 8, (box.top + box.bottom) // 2, double=True)
    for _ in range(20):
        time.sleep(0.25)
        new = [e for e in editors(pid) if e not in before]
        if new:
            time.sleep(0.4)
            return new[0]
    sys.exit(f"no editor opened for {title!r}")


def post_click(hwnd, x, y, double=False):
    where = (y << 16) | (x & 0xFFFF)
    win32gui.PostMessage(hwnd, win32con.WM_MOUSEMOVE, 0, where)
    win32gui.PostMessage(hwnd, win32con.WM_LBUTTONDOWN, win32con.MK_LBUTTON, where)
    win32gui.PostMessage(hwnd, win32con.WM_LBUTTONUP, 0, where)
    if double:
        win32gui.PostMessage(hwnd, win32con.WM_LBUTTONDBLCLK, win32con.MK_LBUTTON, where)
        win32gui.PostMessage(hwnd, win32con.WM_LBUTTONUP, 0, where)


def post_keys(hwnd, keys):
    i = 0
    while i < len(keys):
        if keys[i] == "{" and "}" in keys[i:]:
            name = keys[i + 1:keys.index("}", i)]
            i = keys.index("}", i) + 1
            code = KEYS[name]
            scan = ctypes.windll.user32.MapVirtualKeyW(code, 0)
            win32gui.PostMessage(hwnd, win32con.WM_KEYDOWN, code, 1 | scan << 16)
            win32gui.PostMessage(hwnd, win32con.WM_KEYUP, code, 1 | scan << 16 | 0xC0000000)
        else:
            win32gui.PostMessage(hwnd, win32con.WM_CHAR, ord(keys[i]), 1)
            i += 1
        time.sleep(0.03)


def dump_menu(menu, depth=0):
    for i in range(win32gui.GetMenuItemCount(menu)):
        buffer = ctypes.create_unicode_buffer(200)
        ctypes.windll.user32.GetMenuStringW(menu, i, buffer, 200, win32con.MF_BYPOSITION)
        ident = ctypes.windll.user32.GetMenuItemID(menu, i)
        sub = win32gui.GetSubMenu(menu, i)
        print("  " * depth + (f"{ident:6d}  " if ident not in (-1, 0xFFFFFFFF) else "        ") + (buffer.value or "----"))
        if sub:
            dump_menu(sub, depth + 1)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ctypes.windll.user32.SetProcessDPIAware()
    verb, args = sys.argv[1], sys.argv[2:]
    if verb == "start":
        start(*args)
        sys.exit()
    pid = attach()
    if verb == "windows":
        list_windows(pid)
    elif verb == "children":
        for child in descendants(find(pid, args[0])):
            print(describe(child))
    elif verb == "tree":
        for root in tree_control(pid).roots():
            print(root.text())
            for item in root.children():
                print("   ", item.text())
                for deeper in item.children():
                    print("       ", deeper.text())
    elif verb == "open":
        print(describe(open_item(pid, args[0])))
    elif verb == "view":
        editor = open_item(pid, args[0])
        if len(args) > 3:
            win32gui.MoveWindow(editor, 0, 0, int(args[2]), int(args[3]), True)
            time.sleep(0.4)
        shot(editor, args[1])
        win32gui.PostMessage(editor, win32con.WM_CLOSE, 0, 0)
    elif verb == "shot":
        shot(find(pid, args[1]) if len(args) > 1 else main_window(pid), args[0])
    elif verb == "move":
        win32gui.MoveWindow(find(pid, args[0]), *map(int, args[1:5]), True)
    elif verb == "click":
        post_click(find(pid, args[0]), int(args[1]), int(args[2]), double=len(args) > 3)
    elif verb == "text":
        win32gui.SendMessage(find(pid, args[0]), win32con.WM_SETTEXT, 0, args[1])
    elif verb == "keys":
        post_keys(find(pid, args[0]), args[1])
    elif verb == "menu":
        dump_menu(win32gui.GetMenu(main_window(pid)))
    elif verb == "command":
        win32gui.PostMessage(find(pid, args[1]) if len(args) > 1 else main_window(pid), win32con.WM_COMMAND, int(args[0]), 0)
    elif verb == "close":
        win32gui.PostMessage(find(pid, args[0]), win32con.WM_CLOSE, 0, 0)
    elif verb == "stop":
        win32gui.PostMessage(main_window(pid), win32con.WM_CLOSE, 0, 0)
        time.sleep(2)
        list_windows(pid)
    else:
        sys.exit(__doc__)
