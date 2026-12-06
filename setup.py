"""
Optional py2app freeze — run ON macOS:

  python3 -m pip install --user py2app
  python3 setup.py py2app

Produces dist/TiAmoRompino.app (more self-contained; still unsigned).
"""

from setuptools import setup

APP = ["app.py"]
OPTIONS = {
    "argv_emulation": False,
    "plist": {
        "CFBundleName": "TiAmoRompino",
        "CFBundleDisplayName": "Ti Amo Rompino",
        "CFBundleIdentifier": "it.sorpresa.tiamorompino",
        "CFBundleShortVersionString": "1.0",
        "CFBundleVersion": "1",
        "NSHighResolutionCapable": True,
    },
}

setup(
    app=APP,
    name="TiAmoRompino",
    options={"py2app": OPTIONS},
    setup_requires=["py2app"],
)
