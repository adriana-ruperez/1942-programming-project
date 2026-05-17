""""This class is defined to create enemies with common variables. In enemy.py we
set the different types of enemies"""
import constants
from enemy import Enemy, RegularEnemy, RedEnemy, Bombardier, SuperBombardier
from bullet_main import BulletMain


class EnemyMain:
    def __init__(self, bulletmain: BulletMain):
        """The init function of the class that will manage all the enemy objects"""
        self.enemy_list = []
        self.bulletmain = bulletmain


    def update(self):
        """This function will execute every frame"""
        # It wil check that the enemies on the list are alive
        constants.update_and_remove(self.enemy_list)

    def draw(self):
        """This function will be executed every frame"""
        # Draw the projectiles in a list using the method from resources
        constants.draw_list(self.enemy_list)

    def create_enemy(self, pos_x, pos_y, enemy_type: str):
        """This method will create the enemy of the class determined by the enemy_type string"""
        if enemy_type == "Regular":
            self.enemy_list.append(RegularEnemy(pos_x, pos_y, self.bulletmain))
        if enemy_type == "Red":
            self.enemy_list.append(RedEnemy(pos_x, pos_y, self.bulletmain))
        if enemy_type == "Bombardier":
            self.enemy_list.append(Bombardier(pos_x, pos_y, self.bulletmain))
        if enemy_type == "Superbombardier":
            self.enemy_list.append(SuperBombardier(pos_x, pos_y, self.bulletmain))