import time
import pyxel
import constants


class Bullet:
    def __init__(self, pos_x: int, pos_y: int):
        # Position and speed of the bullet in the screen
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.speed = 3
        #Positions of the bullet sprite in the imagebnak
        self.position_u = 0
        self.position_v = 16
        self.width = constants.sprite_w
        self.height = constants.sprite_h
        #The lifespan is the number of seconds a bullet lasts until it fades once it has hit an enemy
        self.lifespan = 3
        self.created_time = time.time()
        self.is_alive = True

    @property
    def pos_x(self):
        return self.__pos_x

    @pos_x.setter
    def pos_x(self, pos_x: int):
        if type(pos_x) != int:
            raise TypeError("Has to be integenr. Cant be a float")
        else:
            self.__pos_x = pos_x

    @property
    def pos_y(self):
        return self.__pos_y

    @pos_y.setter
    def pos_y(self, pos_y: int):
        if type(pos_y) != int:
            raise TypeError("Has to be an integer value")
        else:
            self.__pos_y = pos_y

    # Property and setter for the speed
    @property
    def speed(self):
        return self.__speed

    # This setter is only for the case that the speed changes in player and enemies projectiles
    @speed.setter
    def speed(self, speed: int):
        # Only change the direction_y to float values
        if type(speed) != int:
            raise TypeError("The speed must be a int")
        else:
            self.__speed = speed

    # Methods for every bullets
    def update(self):
        """This method changes the position of the bullet"""
        self.pos_y -= self.speed
        #After three seconds the bullet dies. This checks if
        #if the bullet is still alive
        self.is_alive = self.check_alive(self.lifespan, self.created_time)

    def draw(self):
        """This function draws the bullet"""
        pyxel.blt(self.pos_x, self.pos_y, 0, self.position_u, self.position_v,
                  self.width, self.height, colkey=0)

    def check_alive(self, lifespan, created_time):
        """Checks that the bullets are alive"""
        if (created_time + lifespan) <= time.time():
            return False
        else:
            return True


# Different types of bullets
class PlayerBullet(Bullet):
    def __init__(self, pos_x: int, pos_y: int):
        super(PlayerBullet, self).__init__(pos_x, pos_y)
        self.speed = 4



class EnemyBullet(Bullet):
    def __init__(self, pos_x: int, pos_y: int, speed_y: int, speed_x=0):
        super(EnemyBullet, self).__init__(pos_x, pos_y)
        self.speed_x = speed_x
        self.speed_y = speed_y
        self.pos_x = pos_x + 4
        # Shows the enemy bullet instead of the player so they don't overlap
        self.position_u = 16
        self.width = 8
        self.height = 8

    def update(self):
        """This function will update in every frame"""
        self.pos_x += self.speed_x
        self.pos_y += self.speed_y