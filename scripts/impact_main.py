import math
import constants
from enemy import RegularEnemy, RedEnemy, SuperBombardier, Bombardier
from player import Player
from enemy_main import EnemyMain
from bullet_main import BulletMain


class ImpactMain:
    """This class is used to check if two characters have collided or a bullet has impact any of them"""

    def __init__(self, player: Player, enemymain: EnemyMain, bulletmain: BulletMain):
        """Declares the parameters for the ImpactMain class."""
        self.__player = player
        self.__enemymain = enemymain
        self.__bulletmain = bulletmain

    # Update all the possible collisions
    def update(self):
        # Check the impacts
        if constants.player_is_alive:
            self.player_bullet_enemy()
            self.enemy_bullet_player()
            self.player_with_enemies()

    # Check impacts:

    def player_with_enemies(self):
        """ Checks impact between player and enemies."""
        for index in range(len(self.__enemymain.enemy_list) - 1, -1, -1):
            if self.impact(self.__player, self.__enemymain.enemy_list[index]):
                    constants.player_lives -= 1
                    constants.player_is_alive = False
                    self.__enemymain.enemy_list[index].is_alive = False


    def enemy_bullet_player(self):
        """Checks if a bullet from the enemy hits the player"""
        for index in range(len(self.__bulletmain.enemy_bullets) - 1, -1, -1):
            if self.impact(self.__player, self.__bulletmain.enemy_bullets[index]):
                    constants.player_lives -= 0
                    constants.player_is_alive = True
                    self.__bulletmain.enemy_bullets[index].is_alive = False

    def player_bullet_enemy(self):
        """Checks if a bullet impacts on an enemy"""
        # For every bullet the player fires we check if it hits an enemy
        for player_index in range(len(self.__bulletmain.player_bullets) - 1, -1, -1):
            for enemy_index in range(len(self.__enemymain.enemy_list) - 1, -1, -1):
                if self.impact(self.__enemymain.enemy_list[enemy_index],
                               self.__bulletmain.player_bullets[player_index]):
                    # If it`s colliding the enemy has one live less, and we delete the projectile that hit the enemy.
                    self.__enemymain.enemy_list[enemy_index].lives -= 1
                    self.__bulletmain.player_bullets[player_index].is_alive = False
                    # Depending on the type of enemy we killed, the score varies.
                    if type(self.__enemymain.enemy_list[enemy_index]) == RegularEnemy:
                        constants.score += 10
                    elif type(self.__enemymain.enemy_list[enemy_index]) == RedEnemy:
                        constants.score += 20
                    elif type(self.__enemymain.enemy_list[enemy_index]) == Bombardier:
                        constants.score += 40
                    elif type(self.__enemymain.enemy_list[enemy_index]) == SuperBombardier:
                        constants.score += 80


    def impact(self, object_1, object_2):
        """This method checks if two objects have collided. Using the Pitagoras Theorem to compute the distance between them,
         if that distance is equal or smaller than the sum of the widths, it returns True"""
        distance = math.sqrt(((object_1.pos_x - object_2.pos_x) ** 2) +
                             ((object_1.pos_y - object_2.pos_y) ** 2))
        if distance < (object_1.width + object_2.width) / 2:
            return True
        else:
            return False