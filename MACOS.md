# vial-macos

Unofficial Apple silicon build based on vial-kb/vial-gui. Adapted from [charlie-hotel’s ARM64 packaging](https://github.com/vial-kb/vial-gui/pull/395) and [tarballz’s HID concurrency fix](https://github.com/vial-kb/vial-gui/pull/407). See COPYING.

Use native Python 3.10 and Apple command line tools or compatible cctools on an ARM64 Mac.

```sh
python3.10 -m venv venv
source venv/bin/activate
pip install -r requirements-mac.txt pytest pytest-qt future
pip install --no-deps fbs==0.9.0
python util/mac-arm64-builder/icon.py
QT_QPA_PLATFORM=offscreen PYTHONPATH=src/main/python python -m pytest -q src/main/python/test
pyinstaller -y Vial.spec
codesign --verify --deep --strict dist/vial-macos.app
QT_QPA_PLATFORM=offscreen dist/vial-macos.app/Contents/MacOS/vial-macos --smoke-test
```

The smoke test substitutes an empty device list. The build uses the PyPI hidapi wheel instead of Vial’s custom source dependency. Physical keyboard behaviour still needs verification. The local app is ad hoc signed and has no Apple notarisation.

For the Corne v4, quit other Vial instances, connect the keyboard via USB, and verify that both halves appear in the layout. Choose File → Save current layout and save a .vil backup before editing. Key changes can take effect immediately. Keep personal backups outside the repository.
