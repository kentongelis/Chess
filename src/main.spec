# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[('./assets/images/imgs-80px/black_bishop.png', '.'), ('./assets/images/imgs-80px/black_king.png', '.'), ('./assets/images/imgs-80px/black_knight.png', '.'), ('./assets/images/imgs-80px/black_pawn.png', '.'), ('./assets/images/imgs-80px/black_queen.png', '.'), ('./assets/images/imgs-80px/black_rook.png', '.'), ('./assets/images/imgs-80px/white_bishop.png', '.'), ('./assets/images/imgs-80px/white_king.png', '.'), ('./assets/images/imgs-80px/white_knight.png', '.'), ('./assets/images/imgs-80px/white_pawn.png', '.'), ('./assets/images/imgs-80px/white_queen.png', '.'), ('./assets/images/imgs-80px/white_rook.png', '.'), ('./assets/images/imgs-128px/black_bishop.png', '.'), ('./assets/images/imgs-128px/black_king.png', '.'), ('./assets/images/imgs-128px/black_knight.png', '.'), ('./assets/images/imgs-128px/black_pawn.png', '.'), ('./assets/images/imgs-128px/black_queen.png', '.'), ('./assets/images/imgs-128px/black_rook.png', '.'), ('./assets/images/imgs-128px/white_bishop.png', '.'), ('./assets/images/imgs-128px/white_king.png', '.'), ('./assets/images/imgs-128px/white_knight.png', '.'), ('./assets/images/imgs-128px/white_pawn.png', '.'), ('./assets/images/imgs-128px/white_queen.png', '.'), ('./assets/images/imgs-128px/white_rook.png', '.'), ('./assets/sounds/capture.wav', '.'), ('./assets/sounds/move.wav', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='main',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['chess.icns'],
)
app = BUNDLE(
    exe,
    name='main.app',
    icon='chess.icns',
    bundle_identifier=None,
)
