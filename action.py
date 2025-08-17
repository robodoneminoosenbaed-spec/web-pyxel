import pyxel
from random import randint

FLOOR_COUNT =4


ITEM_COUNT =8

FLOOR_H =0

FLOOR_SCORE =5



class App:
    def __init__(self):
        pyxel.init(160, 120, title="Pyxel Jump")

        pyxel.load("action.pyxres")

        self.score = 0
        self.player_x = 72
        self.player_y = -16
        self.player_vy = 0
        self.player_is_alive = True

        self.far_cloud = [(-10, 75), (40, 65), (90, 60)]
        self.near_cloud = [(10, 25), (70, 35), (120, 15)]
        self.floor = [
            (i * 240 // FLOOR_COUNT, randint(FLOOR_H + 8, 104), True)
            for i in range(FLOOR_COUNT)
        ]
        self.fruit = [
            (i * 240 // ITEM_COUNT, randint(0, 104), randint(0, 2), True)
            for i in range(ITEM_COUNT)
        ]

        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()
        if not self.player_is_alive:
            return

        self.update_player()

        for i, v in enumerate(self.floor):
            self.floor[i] = self.update_floor(*v)

        for i, v in enumerate(self.fruit):
            self.fruit[i] = self.update_fruit(*v)

    def update_player(self):
        # Aキー
        if pyxel.btn(pyxel.KEY_A):
            self.player_x = max(self.player_x - 2,0)


        # Dキーを押したら右に動く
        if pyxel.btn(pyxel.KEY_D):
            self.player_x = min(self.player_x + 2,pyxel.width - 16)



        self.player_y += self.player_vy
        self.player_vy = min(self.player_vy + 1, 8)

        if self.player_y > pyxel.height:
            self.player_is_alive = False

    def floor_collision(self, x, y):
        return (
            self.player_x + 16 >= x
            and self.player_x <= x + 40
            and self.player_y + 16 >= y
            and self.player_y <= y + 8
            and self.player_vy > 0
        )

    def update_floor(self, x, y, is_active):
        # この下に書いてね
        if is_active:
            if self.floor_collision(x, y):
                is_active = False
                self.score = self.score + FLOOR_SCORE
                self.player_vy = -12
        else:
            y = y + 6

        x -= 4

        if x < -40:
            x += 240
            y = randint(FLOOR_H + 8, 104)
            is_active = True
        return x, y, is_active

    def update_fruit(self, x, y, kind, is_active):
        if is_active and abs(x - self.player_x) < 12 and abs(y - self.player_y) < 12:
            is_active = False
            self.score += (kind + 1) * 100
            self.player_vy = min(self.player_vy, -8)

        x -= 2

        if x < -40:
            x += 240
            y = randint(0, 104)
            kind = randint(0, 2)
            is_active = True

        return (x, y, kind, is_active)

    def draw(self):
        pyxel.cls(12)

        # draw sky
        pyxel.blt(0, 88, 0, 0, 88, 160, 32)

        # draw mountain
        pyxel.blt(0, 88, 0, 0, 64, 160, 24, 12)

        # draw forest
        offset = pyxel.frame_count % 160
        for i in range(2):
            pyxel.blt(i * 160 - offset, 104, 0, 0, 48, 160, 16, 12)

        # draw clouds
        offset = (pyxel.frame_count // 16) % 160
        for i in range(2):
            for x, y in self.far_cloud:
                pyxel.blt(x + i * 160 - offset, y, 0, 64, 32, 32, 8, 12)

        offset = (pyxel.frame_count // 8) % 160
        for i in range(2):
            for x, y in self.near_cloud:
                pyxel.blt(x + i * 160 - offset, y, 0, 0, 32, 56, 8, 12)

        # draw floors
        for x, y, is_active in self.floor:
            pyxel.blt(x, y, 0, 0, 16, 40, 8, 12)

        # draw fruits
        for x, y, kind, is_active in self.fruit:
            if is_active:
                pyxel.blt(x, y, 0, 32 + kind * 16, 0, 16, 16, 12)

        # draw player
        pyxel.blt(
            self.player_x,
            self.player_y,
            0,
            16 if self.player_vy > 0 else 0,
            0,
            16,
            16,
            12,
        )

        # draw score
        s = "SCORE {:>4}".format(self.score)
        pyxel.text(5, 4, s, 1)
        pyxel.text(4, 4, s, 7)

        if not self.player_is_alive:
            pyxel.text(pyxel.width // 2 - 18, pyxel.height // 2 - 4, "GAME OVER", 8)


App()
