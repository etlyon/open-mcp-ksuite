import struct
import unittest
import warnings
import zipfile
from io import BytesIO
from unittest.mock import patch

from open_connectors.apps.ksuite import tools


def package(entries: list[tuple[str, bytes]], compression: int = zipfile.ZIP_DEFLATED) -> bytes:
    out = BytesIO()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        with zipfile.ZipFile(out, "w", compression) as archive:
            for name, body in entries:
                archive.writestr(name, body)
    return out.getvalue()


def overlapping_package() -> bytes:
    """Two different central entries naming the same compressed payload."""
    data = bytearray(package([("a.xml", b"<a><b/></a>")]))
    central = data.index(b"PK\x01\x02")
    eocd = data.index(b"PK\x05\x06", central)
    name_length, extra_length, comment_length = struct.unpack_from("<HHH", data, central + 28)
    entry_length = 46 + name_length + extra_length + comment_length
    duplicate = bytearray(data[central:central + entry_length])
    duplicate[46:46 + name_length] = b"b.xml"
    data[eocd:eocd] = duplicate
    eocd += entry_length
    entries_here, entries_total, central_size = struct.unpack_from("<HHI", data, eocd + 8)
    struct.pack_into("<HHI", data, eocd + 8, entries_here + 1, entries_total + 1, central_size + entry_length)
    return bytes(data)


class PackageLimitTests(unittest.TestCase):
    def test_supported_parts_are_streamed_in_small_reads(self):
        data = package([("word/document.xml", b"<document>" + b"<p/>" * 20_000 + b"</document>")])
        original_open = zipfile.ZipFile.open
        reads: list[int] = []

        class RecordingPart:
            def __init__(self, part):
                self.part = part

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return self.part.__exit__(*args)

            def read(self, size=-1):
                reads.append(size)
                return self.part.read(size)

        def open_part(archive, name, mode="r", pwd=None, *, force_zip64=False):
            return RecordingPart(original_open(archive, name, mode, pwd, force_zip64=force_zip64))

        with patch.object(zipfile.ZipFile, "read", side_effect=AssertionError("whole-part read")), \
                patch.object(zipfile.ZipFile, "open", new=open_part):
            tools.check_package(data, "docx")
        self.assertTrue(reads)
        self.assertTrue(all(0 < size <= 64 * 1024 for size in reads), reads)

    def test_only_stored_and_deflated_parts_are_accepted(self):
        data = package([("word/document.xml", b"<document/>")], zipfile.ZIP_BZIP2)
        with self.assertRaises(tools._TooBig):
            tools.check_package(data, "docx")

    def test_duplicate_names_are_refused(self):
        data = package([("word/document.xml", b"<document/>"), ("word/document.xml", b"<other/>")])
        with self.assertRaises(tools._TooBig):
            tools.check_package(data, "docx")

    def test_overlapping_payloads_are_refused(self):
        with self.assertRaises(tools._TooBig):
            tools.check_package(overlapping_package(), "docx")


if __name__ == "__main__":
    unittest.main()
