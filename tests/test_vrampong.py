import unittest

from vrampong.game import VirtualRAMPong
from vrampong.memory import ADDR_BALL_DX, ADDR_BALL_X, ADDR_SCORE_L, ADDR_SCORE_R, ADDR_STATUS


class TestVirtualRAMPong(unittest.TestCase):
    def test_paddle_bounce_and_register_integrity(self) -> None:
        g = VirtualRAMPong(width=16, height=8, paddle_height=3)
        g.ram.write(ADDR_BALL_X, 2)
        g.ram.write_s8(ADDR_BALL_DX, -1)
        g.move_paddle("L", g.ram.read(0x11) - 1)
        g.step()
        self.assertEqual(g.ram.read_s8(ADDR_BALL_DX), 1)
        self.assertEqual(g.ram.read(ADDR_SCORE_R), 0)

    def test_scoring_updates_ram_registers(self) -> None:
        g = VirtualRAMPong(width=16, height=8, paddle_height=2)
        g.move_paddle("R", 0)
        g.ram.write(ADDR_BALL_X, 15)
        g.ram.write(0x11, 6)
        g.ram.write_s8(ADDR_BALL_DX, 1)
        g.step()
        self.assertEqual(g.ram.read(ADDR_SCORE_L), 1)
        self.assertEqual(g.ram.read(ADDR_STATUS), 1)

    def test_ascii_render_and_hex_dump(self) -> None:
        g = VirtualRAMPong()
        self.assertIn("O", g.render_ascii())
        self.assertIn("0x10:", g.ram.dump_hex(rows=2))


if __name__ == "__main__":
    unittest.main()
