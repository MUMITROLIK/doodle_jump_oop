from settings import CAMERA_LINE


class Camera:
    """
    Камера в этой игре простая:
    если игрок поднялся выше CAMERA_LINE,
    мы двигаем все объекты вниз, а очки увеличиваем на величину сдвига.
    """

    def apply(self, player, platforms) -> int:
        if player.rect.top >= CAMERA_LINE:
            return 0

        dy = CAMERA_LINE - player.rect.top
        player.rect.top = CAMERA_LINE

        for p in platforms:
            p.rect.y += dy

        return dy
