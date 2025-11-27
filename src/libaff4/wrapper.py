from __future__ import annotations
import ctypes
from ctypes import windll


libaff4 = windll.LoadLibrary("lib\\libaff4.dll")

AFF4_version = getattr(libaff4, "AFF4_version")
AFF4_init = getattr(libaff4, "AFF4_init")
AFF4_open = getattr(libaff4, "AFF4_open")
AFF4_object_size = getattr(libaff4, "AFF4_object_size")
AFF4_object_blocksize = getattr(libaff4, "AFF4_object_blocksize")
AFF4_read = getattr(libaff4, "AFF4_read")
AFF4_read.argtypes = (ctypes.c_int, ctypes.c_uint64, ctypes.c_void_p, ctypes.c_int)

AFF4_close = getattr(libaff4, "AFF4_close")

AFF4_init()


class AFF4:
    def __init__(self, handle):
        self.handle = handle
        self.offset = 0

    @staticmethod
    def open(filename: str) -> AFF4:
        handle = AFF4_open(filename.encode())
        return AFF4(handle)

    def read(self, size: int) -> bytes:
        buffer = (ctypes.c_uint8 * size)()
        n = AFF4_read(self.handle, self.offset, buffer, size)
        self.offset += n
        return bytes(buffer)

    def tell(self) -> int:
        return self.offset

    def seek(self, offset: int):
        self.offset = offset

    def close(self):
        AFF4_close(self.handle)
