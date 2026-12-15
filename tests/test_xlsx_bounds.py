"""Archive limits must run before the workbook parser."""
import io, sys, unittest, warnings, zipfile
from contextlib import nullcontext
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import refresh

def archive(entries, method=zipfile.ZIP_DEFLATED):
    output = io.BytesIO()
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', UserWarning)
        with zipfile.ZipFile(output, 'w', compression=method) as z:
            for name, value in entries:
                z.writestr(name, value)
    return output.getvalue()

class ArchiveTests(unittest.TestCase):
    def reject(self, content, message, **limits):
        with patch.multiple(refresh, **limits) if limits else nullcontext():
            with patch.object(refresh.openpyxl, 'load_workbook') as load:
                with self.assertRaisesRegex(ValueError, message):
                    refresh.parse(content)
                load.assert_not_called()

    def test_member_expansion(self):
        data = archive([('xl/worksheets/sheet1.xml', b'x'*1025)])
        self.assertLess(len(data), 1024)
        self.reject(data, 'member size', XLSX_MAX_MEMBER_BYTES=1024)

    def test_aggregate_expansion(self):
        self.reject(archive([('a', b'a'*60), ('b', b'b'*60)]),
                    'expanded size', XLSX_MAX_EXPANDED_BYTES=100)

    def test_member_count(self):
        self.reject(archive([('a', b''), ('b', b'')]),
                    'member count', XLSX_MAX_MEMBERS=1)

    def test_compressed_size(self):
        self.reject(b'x'*101, 'compressed size', XLSX_MAX_COMPRESSED_BYTES=100)

    def test_duplicate_and_unsafe_members(self):
        self.reject(archive([('a', b''), ('a', b'')]), 'duplicate')
        for name in ['../a', '/a', 'a/../b', 'a\\b', 'C:/a']:
            with self.subTest(name=name):
                self.reject(archive([(name, b'')]), 'member path')

    def test_unsupported_compression_and_encryption(self):
        self.reject(archive([('a', b'a')], zipfile.ZIP_BZIP2), 'compression')
        data = bytearray(archive([('a', b'a')]))
        central = data.index(b'PK\x01\x02')
        data[central+8] |= 1
        self.reject(bytes(data), 'encrypted')

    def test_malformed_and_empty(self):
        for data in [b'not xlsx', archive([])]:
            self.reject(data, 'XLSX')

    def test_exact_boundaries_accepted(self):
        for method in [zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED]:
            data = archive([('a', b'a'*10), ('b', b'b'*10)], method)
            with patch.multiple(refresh, XLSX_MAX_COMPRESSED_BYTES=len(data),
                                XLSX_MAX_MEMBERS=2, XLSX_MAX_MEMBER_BYTES=10,
                                XLSX_MAX_EXPANDED_BYTES=20):
                self.assertIsNone(refresh.validate_xlsx(data))
