
import pyxel
import constants
from group_main import GroupMain
from player import Player
from bullet_main import BulletMain
from impact_main import ImpactMain
from background_main import BackgroundMain
from enemy_main import EnemyMain


class App:
    """Gathers all the objects and starts up the game"""
    def __init__(self):

        # Calls the objects that we have already created:
        self.bulletmain = BulletMain()
        self.enemymain = EnemyMain(self.bulletmain)
        self.groupmain = GroupMain(self.enemymain)
        self.backgroundmain = BackgroundMain(constants.screen_w, constants.screen_h, self.groupmain)
        self.player = Player(int(120), int(120), self.bulletmain)
        self.impactmain = ImpactMain(self.player, self.enemymain, self.bulletmain)

        # Game loop is true when player is playing (not dead).
        self.__game_loop = False

        # Initialize pyxel
        pyxel.init(constants.screen_w, constants.screen_h + 8, title="1942 Retro Game")
        pyxel.load('../assets/App.pyxres')
        pyxel.run(self.update, self.draw)


    def update(self):
        """"
        If game loop = True, all objects are updated. The quit key is checked and the game over function is checked
        if the player lives are 0 and the blast is drawn
        """
        if self.__game_loop:
            # The game will exit when the user presses the Q button
            if pyxel.btnp(pyxel.KEY_Q):
                pyxel.quit()
            # When the player is shot a blast appears and the player loses one life
            if self.player.blast:
                if constants.player_lives <= 0:
                    self.game_over()
                self.backgroundmain.position_v = 240 * 8
                self.backgroundmain.initial_screen = True
                self.__game_loop = False

            # ImpactMain update
            self.impactmain.update()
            # BackgroundMain update
            self.backgroundmain.update()
            # Player update
            self.player.update()
            # Update of the enemies: Updates the enemymain
            self.enemymain.update()
            # Creation of the enemies: Updates the group main
            self.groupmain.update()
            # Update of the projectiles from the bulletmain
            self.bulletmain.update()
            # Update of the collisions from the impact main
            self.impactmain.update()


        else:
            #When the game loop is not True then we are at the intial scene or at the gameover scene

            # If the player still has lives the game can continue if the user presses the key return (enter)
            if constants.player_lives > 0:
                if pyxel.btnp(pyxel.KEY_RETURN):
                    self.__game_loop = True
                    constants.player_is_alive = True
                    self.player.blast = False
                    self.backgroundmain.initial_screen = False
            # At any moment during the game the background needs to be showing, so its update is always happening
            self.backgroundmain.update()

    def draw(self):
        """All the objects are drawn in screen"""
        # If game loop is true, everything is shown on screen
        if self.__game_loop:
            # Draw background
            self.backgroundmain.draw()
            # Draw bullets
            self.bulletmain.draw()
            # Draw player
            self.player.draw()
            # Draw enemies
            self.enemymain.draw()

        # If the game loop is false the background is still drawn but the objects disappear
        else:
            self.backgroundmain.draw()

    def game_over(self):
        self.backgroundmain.game_over = True
        self.__game_loop = False



App()