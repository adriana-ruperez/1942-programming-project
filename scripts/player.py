import time
import pyxel
import constants
from bullet_main import BulletMain


class Player:

    def __init__(self, pos_x: int, pos_y: int, bulletmain: BulletMain):
        """Initializes the player in an (x,y) position. The player object is associated with the
        BulletMain object which will use to create the PlayerBullets"""
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.player_speed = 3
        # Position (u,v) is the position of the player on the image bank
        self.__position_u = 0
        self.__position_v = 0
        #We set the boolean to False
        self.blast = False
        self.__bullets_per_min = 200
        self.__time_shots = 0
        self.__bulletmain = bulletmain

    # Property and setter for pos_x
    @property
    def pos_x(self):
        return self.__pos_x

    @pos_x.setter
    def pos_x(self, pos_x: int):
        if type(pos_x) != int:
            raise TypeError("It can't be a float")
        else:
            self.__pos_x = pos_x

    @property
    def pos_y(self):
        return self.__pos_y

    @pos_y.setter
    def pos_y(self, pos_y: int):
        if type(pos_y) != int:
            raise TypeError("The position must be an int")
        else:
            self.__pos_y = pos_y

    @property
    def width(self):
        return constants.sprite_w


    @property
    def height(self):
        return constants.sprite_h


    # Boolean value turns to True of the player explodes
    @property
    def blast(self):
        return self.__blast

    @blast.setter
    def blast(self, blast: bool):
        if type(blast) != bool:
            raise TypeError("Has to be a boolean variable")
        else:
            self.__blast = blast


    def update(self):
        # only can be perfomed while the player is alive
        if constants.player_is_alive:
            self.move()

            # Only when it has passed enough time between shots(time_shots) then the player can shoot
            if time.time() > self.__time_shots and pyxel.btn(pyxel.KEY_SPACE):
                self.__time_shots = time.time() + self.__bullets_per_min / 1000
                self.shoot()

    def draw(self):
        """This function draws the player on screen"""
        #Only when the player is alive
        if constants.player_is_alive:
                self.player_images()
        # If the player is not alive, print blast of the player on screen
        else:
            self.player_blast()
        pyxel.blt(self.pos_x, self.pos_y, 0, self.__position_u, self.__position_v, self.width, self.height,
                  colkey=8)


    def shoot(self):
        """ This method creates a bullet shot by the player. The bullet's attributes are
         defined in the BulletMain class"""
        self.__bulletmain.create_bullet(self.pos_x, self.pos_y, "PlayerBullet")


    def move(self):
        """Function to control the direction of the player depending on the arrow keys the user presses"""
        if pyxel.btn(pyxel.KEY_LEFT) and self.pos_x != 0:
            self.pos_x -= self.player_speed
        #The player can move in all directions but always inside the dimensions of the screen, taking into
        #account the sprite's with and height
        if pyxel.btn(pyxel.KEY_RIGHT) and self.pos_x < constants.screen_w - self.width:
            self.pos_x += self.player_speed
        if pyxel.btn(pyxel.KEY_DOWN) and self.pos_y < constants.screen_h - self.height:
            self.pos_y += self.player_speed
        if pyxel.btn(pyxel.KEY_UP) and self.pos_y != 0:
            self.pos_y -= self.player_speed


    def player_images(self):
        """This method changes the variables self.position_u and self.position_u which are responsible of
         showing a certain image of the imagebank. This way, this method allows to change the image of the
         player plane depending on its movement"""
        # Update the helix movement every frame. Changes between 0 and 16 in position_u
        if self.__position_u == 0:
            self.__position_u = 16
        else:
            self.__position_u = 0

    def player_blast(self):
        """This method animates the blast of the player which is run every three frame"""

        if pyxel.frame_count % 4 == 0:
            self.__position_v = 128
            if self.__position_u < 95:
                self.__position_u += 16
            else:
                self.blast = True
                self.__position_u = 0
                self.__position_v = 0