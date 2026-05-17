import random
import pyxel
import constants

from enemy_main import EnemyMain


class GroupMain:
    def __init__(self, enemy_manager: EnemyMain):
        self.enemymain = enemy_manager
        self.group_list = []
        self.group = 1
        self.group_appear = False
        self.bombardier = False
        self.super_bombardier = False
        self.player_invincible = False

    def update(self):
        """This function updates every frame"""
        # It will create a new group everytime the previous group is over
        if constants.player_lives > 0 and self.group == 1:
            self.group_1()
            if self.group == 1 and len(self.enemymain.enemy_list) == 0:
                self.group_1()
            if len(self.enemymain.enemy_list) >= 10:
                self.group = 2
        elif constants.player_lives > 0 and self.group == 2:
            if len(self.enemymain.enemy_list) == 0:
                self.group_appear = True
            if self.group_appear:
                self.group_2()
            if len(self.enemymain.enemy_list) >= 15:
                self.group = 3
                self.group_appear = True
        elif constants.player_lives > 0 and self.group == 3:
            if len(self.enemymain.enemy_list) == 0:
                self.group_appear = True
            if self.group_appear:
                self.group_3()
            if len(self.enemymain.enemy_list) >= 20:
                self.group = 4
        elif constants.player_lives > 0 and self.group == 4:
            if len(self.enemymain.enemy_list) <= 5:
                self.group_appear = True
            if self.group_appear:
                self.group_4()
            if len(self.enemymain.enemy_list) >= 30:
                self.group_appear = False
        # This will make the player invincible when he looses a life
        if not constants.player_is_alive and not self.player_invincible:
            if self.group != 0:
                self.group -= 1
            self.enemymain.enemy_list.clear()
            self.player_invincible = True
        elif constants.player_is_alive:
            self.player_invincible = False


    def group_1(self):
        """"1st group: Regular & Red planes"""
        if pyxel.frame_count % 10 == 0:
            self.enemymain.create_enemy(0, 0, "Regular")
        if pyxel.frame_count % 20 == 0:
            self.enemymain.create_enemy(0, 0, "Red")

    def group_2(self):
        """"2nd group: Regular & Red planes & 1 Bombardier"""
        if pyxel.frame_count % 10 == 0:
            self.enemymain.create_enemy(0, 0, "Regular")
        if pyxel.frame_count % 20 == 0:
            self.enemymain.create_enemy(0, 0, "Red")
        if not self.bombardier:
            self.enemymain.create_enemy(random.randint(10, 120), 100, "Bombardier")
            self.bombardier = True

    def group_3(self):
        """"3rd group: Regular & Red planes, 1 Bombardier & 1 SuperBombardier"""
        if pyxel.frame_count % 10 == 0:
            self.enemymain.create_enemy(0, 0, "Regular")
        if pyxel.frame_count % 20 == 0:
            self.enemymain.create_enemy(0, 0, "Red")
        if not self.bombardier:
            self.enemymain.create_enemy(random.randint(10, 120), 100, "Bombardier")
            self.bombardier = True
        if not self.super_bombardier:
            self.enemymain.create_enemy(constants.screen_w // 2, 0, "Superbombardier")
            self.super_bombardier = True

    def group_4(self):
        """"The first group will have Regular and Red planes and a Bombardier and a SuperBombardier"""
        if pyxel.frame_count % 10 == 0:
            self.enemymain.create_enemy(0, 0, "Regular")
        if pyxel.frame_count % 20 == 0:
            self.enemymain.create_enemy(0, 0, "Red")
        if pyxel.frame_count % 100 == 0:
            self.enemymain.create_enemy(random.randint(10, 120), 100, "Bombardier")
        if not self.super_bombardier:
            self.enemymain.create_enemy(constants.screen_w // 2, 0, "Superbombardier")
            self.super_bombardier = True