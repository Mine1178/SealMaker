# -*- mode: python ; coding: utf-8 -*-
# SealMaker v1.6.0 打包配置（PyInstaller onefile / --windowed 无控制台）
# 入口：SealMaker_v1.6.0.py
# 体积精简：仅排除运行时零引用的重型/罕见依赖（mupdf-devel、AVIF 解码器），
#           其余（PyMuPDF C 引擎、NumPy、Pillow、tkinter+tcl/tk、本地模块）必须保留。
import os

# SPECPATH 由 PyInstaller 预置为 spec 文件所在目录
APP_NAME = "SealMaker_v1.6.0"

block_cipher = None

a = Analysis(
    [os.path.join(SPECPATH, "SealMaker_v1.6.0.py")],
    pathex=[SPECPATH],
    binaries=[],
    datas=[(os.path.join(SPECPATH, "sponsors"), "sponsors")],
    hiddenimports=["pdf_stamper", "ui_widgets", "sponsor_widget", "numpy", "PIL", "fitz"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        # 运行时零引用，可安全剔除
        "pymupdf.mupdf-devel",
        "PIL._avif", "PIL.AvifImagePlugin",
        "matplotlib", "scipy", "pandas",
        "PyQt5", "PyQt6", "PySide2", "PySide6",
        "setuptools", "pytest", "pip", "wheel", "pyinstaller",
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

# 去重：libopenblas 被同时收集到「根目录」与「numpy.libs\」两份完全相同，
# 运行时 numpy 只认 numpy.libs\ 那份，根目录副本纯属冗余，删之省约 4MB。
_numpy_libs_bases = {os.path.basename(t[0]) for t in a.binaries if t[0].startswith("numpy.libs\\")}
a.binaries = [t for t in a.binaries
              if not (("\\" not in t[0]) and os.path.basename(t[0]) in _numpy_libs_bases)]

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name=APP_NAME,
    debug=False,
    bootloader_ignore_signals=False,
    strip=True,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=os.path.join(SPECPATH, "app.ico"),
)
