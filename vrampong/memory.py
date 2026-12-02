"""256-byte Virtual RAM buffer and memory-mapped hardware register layout."""

ADDR_BALL_X = 0x10
ADDR_BALL_Y = 0x11
ADDR_BALL_DX = 0x12  # signed byte encoded via 0..255
ADDR_BALL_DY = 0x13  # signed byte encoded via 0..255
ADDR_PADDLE_L = 0x14
ADDR_PADDLE_R = 0x15
ADDR_SCORE_L = 0x16
ADDR_SCORE_R = 0x17
ADDR_TICKS = 0x18
ADDR_STATUS = 0x19  # 0 = running, 1 = scored reset

VRAM_SIZE = 256


class VirtualRAM:
    """Explicit 256-byte addressable RAM with signed byte helpers and hex dump."""

    def __init__(self, size: int = VRAM_SIZE) -> None:
        self.data = bytearray(size)

    def read(self, addr: int) -> int:
        return self.data[addr & 0xFF]

    def write(self, addr: int, val: int) -> None:
        self.data[addr & 0xFF] = val & 0xFF

    def read_s8(self, addr: int) -> int:
        v = self.read(addr)
        return v - 256 if v >= 128 else v

    def write_s8(self, addr: int, val: int) -> None:
        self.write(addr, val & 0xFF)

    def dump_hex(self, rows: int = 2) -> str:
        """Return a 16-byte-per-row hex dump of Virtual RAM registers."""
        lines = []
        for r in range(rows):
            base = r * 16
            chunk = " ".join(f"{self.data[base + c]:02X}" for c in range(16))
            lines.append(f"0x{base:02X}: {chunk}")
        return "\n".join(lines)
