import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image

class Delivery(unittest.TestCase):
    def test_checks(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            def check(expected):
                result = subprocess.run([sys.executable, str(Path(__file__).resolve().parents[1]/'scripts/check_delivery.py'), folder, '--count','2','--long-edge','32'],capture_output=True)
                self.assertEqual(result.returncode, expected, result.stderr)
            Image.new('RGB',(16,32)).save(root/'a.png')
            check(1)
            b = root/'b.png'
            Image.new('RGB',(32,16)).save(b)
            check(0)
            b.write_bytes((root/'a.png').read_bytes())
            check(1)
            b.write_bytes(b'broken')
            check(1)
            Image.new('RGB',(16,16)).save(b)
            check(1)
