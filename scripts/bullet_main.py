
from bullet import Bullet, PlayerBullet, EnemyBullet
import constants


class BulletMain:
    """This class creates and manages all the bullets, the ones from the enemies and the ones
    from the player. The methods defined inside this class create the bullet, draws it and updates it"""
    def __init__(self):
        self.player_bullets = []
        self.enemy_bullets = []

    def update(self):
        """This function updates every frame"""
        # Updates the bullets for every element of the list.
        constants.update_and_remove(self.player_bullets)
        constants.update_and_remove(self.enemy_bullets)

    def draw(self):
        """Draw the projectiles in a list using the method from resources"""
        constants.draw_list(self.player_bullets)
        constants.draw_list(self.enemy_bullets)

    def create_bullet(self, pos_x: int, pos_y: int, bullet_type: str):
        """This function returns the object bullet which can be: PlayerBullet or EnemyBullet"""
        if bullet_type == "PlayerBullet":
            self.player_bullets.append(PlayerBullet(pos_x, pos_y))
        if bullet_type == "EnemyBullet":
            self.enemy_bullets.append(EnemyBullet(pos_x, pos_y, 3))
        if bullet_type == "BombardierBullet":
            self.enemy_bullets.append(EnemyBullet(pos_x, pos_y, 2))
            self.enemy_bullets.append(EnemyBullet(pos_x, pos_y, -2))
            self.enemy_bullets.append(EnemyBullet(pos_x, pos_y, 2, -2))
            self.enemy_bullets.append(EnemyBullet(pos_x, pos_y, -2, -2))
            self.enemy_bullets.append(EnemyBullet(pos_x, pos_y, 2, 2))
            self.enemy_bullets.append(EnemyBullet(pos_x, pos_y, -2, 2))
            self.enemy_bullets.append(EnemyBullet(pos_x, pos_y, 0, -2))
            self.enemy_bullets.append(EnemyBullet(pos_x, pos_y, 0, -2))