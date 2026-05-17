import random
import pyxel
from bullet_main import BulletMain
import constants


# Enemy parent class.Contains all common attributes for all enemies
class Enemy:
    # Declaration of the Enemy init method with all the attributes from the class

    def __init__(self, pos_x: int, pos_y: int, bulletmain: BulletMain):
        # Basic variables of enemy
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.width = constants.sprite_w
        self.height = constants.sprite_h
        self.bulletmain = bulletmain
        self.is_alive = True
        self.lives = 1

        # Property and setter for pos_x
        @property
        def pos_x(self):
            return self.__pos_x

        @pos_x.setter
        def pos_x(self, pos_x: int):
            # Only change the pos_x to float values
            if type(pos_x) != int:
                raise TypeError("Must be an integer value")
            else:
                self.__pos_x = pos_x

        # Property and setter for pos_y
        @property
        def pos_y(self):
            return self.__pos_y

        @pos_y.setter
        def pos_y(self, pos_y: int):
            # Only change the pos_y to float values
            if type(pos_y) != int:
                raise TypeError("Must be an integer value")
            else:
                self.__pos_y = pos_y

        # Property and setter for projectile

        @property
        def bulletmain(self):
            return self.__bulletmain

        @bulletmain.setter
        def bullet(self, bulletmain: BulletMain):
            if type(bulletmain) != BulletMain:
                raise TypeError("Projectile manager must be an object of class BulletMain")
            self.__bulletmain = bulletmain

    # Check if the enemy should be deleted (die)
    def check_alive(self):
        if self.lives <= 0:
            self.is_alive = False
        else:
            self.is_alive = True


# Enemy child classes. Each will contain a sprite specific for each class.
class RegularEnemy(Enemy):
    def __init__(self, pos_x: int, pos_y: int, bulletmain: BulletMain):
        super().__init__(pos_x, pos_y, bulletmain)
        self.position_u = 0
        self.position_v = 32
        self.height = 16
        self.width = 16
        self.transparent_color = 4
        self.change_sprite = 1
        self.change_sprite_2 = 0
        self.direction = 1

    def update(self):
        """This function will update every frame"""
        # This if the way the Regular enemies will shot creating a proyectile at a random time
        if (pyxel.frame_count % random.randint(120, 180) == 0):
            self.bulletmain.create_bullet(self.pos_x, self.pos_y, "EnemyBullet")
        # Check if the enemy has to be deleted -> All enemy update methods need to have this:
        self.check_alive()
        # Si se acerca al extremo del mapa cambia su direccion
        if self.pos_x >= 120:
            self.direction = -1
            self.change_sprite = 1
            self.change_sprite_2 = 0
        elif self.pos_x <= 0:
            self.direction = 1
            self.change_sprite = 1
            self.change_sprite_2 = 0
        self.pos_x += self.direction
        self.pos_y = int(44 * (2 - self.pos_x / 87))

    def draw(self):
        """Animates the regular enemy. Changes the sprite to simulate rotation"""
        if self.pos_y < 45:
            if self.change_sprite_2 == 0:
                if self.change_sprite % 2 == 0:
                    self.position_u = 0
                    self.change_sprite += 1
                else:
                    self.position_u = 16
                    self.change_sprite += 1
            elif self.change_sprite == 0:
                if self.change_sprite % 2 == 0:
                    self.position_u = 32
                    self.change_sprite += 1
                else:
                    self.position_u = 48
                    self.change_sprite += 1
        # Animate on the loop
        if 62 > self.pos_y >= 58 and self.change_sprite_2 == 0:
            self.position_u = 64
            self.change_sprite_2 = 1
        elif self.pos_y >= 62:
            self.position_u = 80
        elif 62 > self.pos_y >= 58 and self.change_sprite_2 == 1:
            self.position_u = 96
            self.change_sprite = 0
            # Draw plane
        pyxel.blt(self.pos_x, self.pos_y, 0, self.position_u, self.position_v, self.width, self.height,
                  self.transparent_color)


class RedEnemy(Enemy):
    def __init__(self, pos_x: int, pos_y: int, bulletmain: BulletMain):
        super().__init__(pos_x, pos_y, bulletmain)
        self.position_u = 0
        self.position_v = 48
        self.height = 16
        self.width = 16
        self.transparent_color = 11
        self.change_sprite = 0
        self.change_sprite_2 = 0
        self.direction = 1

    def update(self):
        # Regular enemies will fire a bullet at a random time
        if (pyxel.frame_count % random.randint(100, 200) == 0):
            self.bulletmain.create_bullet(self.pos_x, self.pos_y, "EnemyBullet")
        # Check if the enemy is alive. If not,  it is deleted
        self.check_alive()
        #When the player is near the edge of the screen it changes the direction
        if self.pos_y >= 120:
            self.direction = -1
            self.change_sprite = 0
            self.change_sprite_2 = 1
        elif self.pos_y <= 0:
            self.direction = 1
            self.change_sprite = 0
            self.change_sprite_2 = 0
        self.pos_y += self.direction
        # Whe take a formula m(y-64)**2 + n=X making a parabola with centre in x=64 if we make a full parabola
        # whe can adjust m for the width and 64 for the centre
        self.pos_x = int(self.pos_y * (2 - self.pos_y / 64))

    def draw(self):
        """This function draws and animates the red enemy"""
        if self.pos_x < 55:
            if self.change_sprite == 1:
                self.position_u = 64
            elif self.change_sprite == 0:
                self.position_u = 0
        # Animation on the loop
        if 58 > self.pos_x >= 55 and self.change_sprite == 0:
            self.position_u = 16
            self.change_sprite = 1
        elif self.pos_x >= 58 and self.change_sprite == 1:
            if self.change_sprite_2 == 1:
                self.position_u = 80
            elif self.change_sprite_2 == 0:
                self.position_u = 32
        elif 58 > self.pos_x >= 55 and self.change_sprite == 1:
            self.position_u = 48
        # Draw the plane
        pyxel.blt(self.pos_x, self.pos_y, 0, self.position_u, self.position_v, self.width, self.height,
                  self.transparent_color)


class Bombardier(Enemy):
    def __init__(self, pos_x: float, pos_y: float, bulletmain: BulletMain):
        super().__init__(pos_x, pos_y, bulletmain)
        self.position_u = 0
        self.position_v = 64
        self.height = 16
        self.width = 16
        self.transparent_color = 4
        self.direction = 1
        self.change_direction = 0
        self.lives = 3

    def update(self):
        """This function will update every frame"""
        # Checks if the enemy is alive or killed
        self.check_alive()
        # Program the movement of the Bombardier
        if self.pos_y != 50:
            self.pos_y -= self.direction
        if self.pos_y == 50 and (pyxel.frame_count % 100 == 0):
            if (pyxel.frame_count % 400 == 0):
                self.bulletmain.create_bullet(self.pos_x, self.pos_y, "BombardierBullet")
            if (pyxel.frame_count % 3 == 0):
                self.direction = -1
            else:
                self.direction = 1
            self.pos_y -= self.direction
        if self.pos_y == 100:
            self.direction = 1
        elif self.pos_y <= 0:
            self.direction = -1
        if self.pos_x >= constants.screen_w + constants.sprite_w + 10 or self.pos_y >= constants.screen_h + constants.sprite_h + 10:
            self.is_alive = False

    def draw(self):
        """Animates the bombardier"""
        # Draws the bombardier
        pyxel.blt(self.pos_x, self.pos_y, 0, self.position_u, self.position_v, self.width, self.height,
                  self.transparent_color)
        # Animates the bombardier
        if self.direction < 0:
            self.position_v = 64
            if self.change_direction % 2 == 0:
                self.position_u = 32
                self.change_direction += 1
            else:
                self.position_u = 48
                self.change_direction += 1
        elif self.direction > 0:
            self.position_v = 64
            if self.change_direction % 2 == 0:
                self.position_u = 0
                self.change_direction += 1
            else:
                self.position_u = 16
                self.change_direction += 1


class SuperBombardier(Enemy):
    def __init__(self, pos_x: float, pos_y: float, bulletmain: BulletMain):
        super().__init__(pos_x, pos_y, bulletmain)
        self.position_u = 0
        self.position_v = 80
        self.height = 16
        self.width = 32
        self.transparent_color = 4
        self.direction = 1
        self.change_direction = 0
        self.lives = 5

    def update(self):
        """This function will update every frame"""
        # Check if the enemy has to be deleted -> All enemy update methods need to have this:
        self.check_alive()
        # It will move until the position y=50 it will stop wait shoot and move until it changes direction
        # and do the same
        if self.pos_y != 50:
            self.pos_y += self.direction
        if self.pos_y == 50 and (pyxel.frame_count % 400 == 0):
            self.bulletmain.create_bullet(self.pos_x, self.pos_y, "BombardierBullet")
            self.pos_y += self.direction
        if self.pos_y == 100:
            self.direction = -1
        elif self.pos_y <= 0:
            self.direction = 1
        if self.pos_x >= constants.screen_w + constants.sprite_w + 10 or self.pos_y >= constants.screen_h + constants.sprite_h + 10:
            self.is_alive = False

    def draw(self):
        """This function draws and animates the super bombardier"""
        # Draw the super bombardier
        pyxel.blt(self.pos_x, self.pos_y, 0, self.position_u, self.position_v, self.width, self.height,
                  self.transparent_color)
        # Animate the super bombardier
        if self.direction < 0:
            self.position_v = 80
            if self.change_direction % 2 == 0:
                self.position_u = 0
                self.change_direction += 1
            else:
                self.position_u = 32
                self.change_direction += 1
        elif self.direction > 0:
            self.position_v = 96
            if self.change_direction % 2 == 0:
                self.position_u = 0
                self.change_direction += 1
            else:
                self.position_u = 32
                self.change_direction += 1