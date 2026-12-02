"""Memory-mapped Pong engine operating purely inside 256-byte Virtual RAM."""

from vrampong.memory import (
    ADDR_BALL_DX,
    ADDR_BALL_DY,
    ADDR_BALL_X,
    ADDR_BALL_Y,
    ADDR_PADDLE_L,
    ADDR_PADDLE_R,
    ADDR_SCORE_L,
    ADDR_SCORE_R,
    ADDR_STATUS,
    ADDR_TICKS,
    VirtualRAM,
)


class VirtualRAMPong:
    """Pong simulation whose entire mutable state lives inside VirtualRAM."""

    def __init__(self, width: int = 32, height: int = 12, paddle_height: int = 3) -> None:
        self.width = width
        self.height = height
        self.paddle_height = paddle_height
        self.ram = VirtualRAM()
        self.reset_ball(dx=1, dy=1)
        self.ram.write(ADDR_PADDLE_L, (height - paddle_height) // 2)
        self.ram.write(ADDR_PADDLE_R, (height - paddle_height) // 2)

    def reset_ball(self, dx: int = 1, dy: int = 1) -> None:
        self.ram.write(ADDR_BALL_X, self.width // 2)
        self.ram.write(ADDR_BALL_Y, self.height // 2)
        self.ram.write_s8(ADDR_BALL_DX, dx)
        self.ram.write_s8(ADDR_BALL_DY, dy)

    def move_paddle(self, side: str, target_y: int) -> None:
        clamped = max(0, min(self.height - self.paddle_height, target_y))
        addr = ADDR_PADDLE_L if side == "L" else ADDR_PADDLE_R
        self.ram.write(addr, clamped)

    def step(self) -> None:
        bx = self.ram.read(ADDR_BALL_X) + self.ram.read_s8(ADDR_BALL_DX)
        by = self.ram.read(ADDR_BALL_Y) + self.ram.read_s8(ADDR_BALL_DY)
        dx = self.ram.read_s8(ADDR_BALL_DX)
        dy = self.ram.read_s8(ADDR_BALL_DY)

        if by <= 0 or by >= self.height - 1:
            dy = -dy
            by = max(0, min(self.height - 1, by))

        pl = self.ram.read(ADDR_PADDLE_L)
        pr = self.ram.read(ADDR_PADDLE_R)
        self.ram.write(ADDR_STATUS, 0)

        if bx <= 1 and dx < 0:
            if pl <= by < pl + self.paddle_height:
                dx = -dx
                bx = 1
            elif bx <= 0:
                self.ram.write(ADDR_SCORE_R, (self.ram.read(ADDR_SCORE_R) + 1) & 0xFF)
                self.ram.write(ADDR_STATUS, 1)
                self.reset_ball(dx=1, dy=dy)
                self.ram.write(ADDR_TICKS, (self.ram.read(ADDR_TICKS) + 1) & 0xFF)
                return

        if bx >= self.width - 2 and dx > 0:
            if pr <= by < pr + self.paddle_height:
                dx = -dx
                bx = self.width - 2
            elif bx >= self.width - 1:
                self.ram.write(ADDR_SCORE_L, (self.ram.read(ADDR_SCORE_L) + 1) & 0xFF)
                self.ram.write(ADDR_STATUS, 1)
                self.reset_ball(dx=-1, dy=dy)
                self.ram.write(ADDR_TICKS, (self.ram.read(ADDR_TICKS) + 1) & 0xFF)
                return

        self.ram.write(ADDR_BALL_X, bx)
        self.ram.write(ADDR_BALL_Y, by)
        self.ram.write_s8(ADDR_BALL_DX, dx)
        self.ram.write_s8(ADDR_BALL_DY, dy)
        self.ram.write(ADDR_TICKS, (self.ram.read(ADDR_TICKS) + 1) & 0xFF)

    def render_ascii(self) -> str:
        bx, by = self.ram.read(ADDR_BALL_X), self.ram.read(ADDR_BALL_Y)
        pl, pr = self.ram.read(ADDR_PADDLE_L), self.ram.read(ADDR_PADDLE_R)
        rows = ["+" + "-" * self.width + "+"]
        for y in range(self.height):
            line = [" "] * self.width
            if pl <= y < pl + self.paddle_height:
                line[0] = "|"
            if pr <= y < pr + self.paddle_height:
                line[-1] = "|"
            if y == by and 0 <= bx < self.width:
                line[bx] = "O"
            rows.append("|" + "".join(line) + "|")
        rows.append("+" + "-" * self.width + "+")
        return "\n".join(rows)


def main() -> None:
    game = VirtualRAMPong()
    for _ in range(12):
        game.step()
    print(game.render_ascii())
    print("\nVirtual RAM Registers:")
    print(game.ram.dump_hex(rows=2))


if __name__ == "__main__":
    main()
