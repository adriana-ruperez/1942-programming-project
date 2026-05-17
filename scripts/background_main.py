import pyxel
import constants
from group_main import GroupMain


class BackgroundMain:
    def __init__(self, screen_w: int, screen_h: int, groupmain: GroupMain):
        self.screen_w = screen_w
        self.screen_h = screen_h
        self.position_v = 240 * 8

        # Variables for the different scenes of the game
        self.game_over = False
        self.initial_screen = True

        self.__groupmain = groupmain

        self.__background_roll_step = 1

    # Properties and setters for width and height of the screen
    @property
    def screen_w(self):
        return self.__screen_w

    @screen_w.setter
    def screen_w(self, screen_w: bool):
        if type(screen_w) != int:
            raise TypeError("Has to be an integer value")
        self.__screen_w = screen_w

    @property
    def screen_h(self):
        return self.__screen_h

    @screen_h.setter
    def screen_h(self, screen_h: int):
        if type(screen_h) != int:
            raise TypeError("Has to be an integer value")
        self.__screen_h = screen_h

    # Property and setter for position_v -> It`s changed in App.class
    @property
    def position_v(self):
        return self.__position_v

    @position_v.setter
    def position_v(self, position_v: int):
        if type(position_v) != int:
            raise TypeError("Position_v must be an int")
        self.__position_v = position_v

    # Property and setter for game_over
    @property
    def game_over(self):
        return self.__game_over

    @game_over.setter
    def game_over(self, game_over: bool):
        if type(game_over) != bool:
            raise TypeError("Game over must be a bool")
        self.__game_over = game_over

    # Property and setter for initial_screen
    @property
    def initial_screen(self):
        return self.__initial_screen

    @initial_screen.setter
    def initial_screen(self, initial_screen: bool):
        if type(initial_screen) != bool:
            raise TypeError("Initial screen must be a bool")
        self.__initial_screen = initial_screen

    # Methods for backgroundmain class
    def update(self):
        # The background updates after pressing enter and before dying
        if (not self.initial_screen) and (not self.game_over):
            # We actualize the background to change
            self.position_v -= self.__background_roll_step
            # If the background has reached position_v = 0 then it goes back to its initial position
            if self.position_v == 0:
                self.position_v = 240 * 8

    def draw(self):
        """Draws the background"""
        if not self.game_over:
            # Check if we are at the initial screen, if we are, draw it
            if self.initial_screen:
                # Background: Initial screen
                pyxel.cls(0)
                # Draw the initial screen
                pyxel.rect(0,0, 200, 200, 1)
                pyxel.text(35, 66, "1942 RETRO GAME", pyxel.frame_count % 16)
                pyxel.text(28, 25, "--- PRESS ENTER ---", 13)
            # If we are not in the initial screen  we draw the background of the game
            else:
                # The background roll is changed in the update method.
                pyxel.cls(0)
                # Draw background
                pyxel.bltm(x=0, y=0, tm=0, u=0, v=self.position_v, w=self.screen_w,
                           h=self.screen_h)
                # Draw black rectangle to display the hearts and score
                pyxel.bltm(x=0, y=0, tm=0, u=16 * 8, v=239 * 8, w=self.screen_w,
                           h=self.screen_h + 1, colkey=2)
                # Calls the method that paints the lives
                self.draw_hearts()
                pyxel.text(80, 130, f"Score: {constants.score}", 7)
                pyxel.text(45, 130, f"Group: {self.__groupmain.group}", 5)


        else:
            self.gameover_scenario()

    def gameover_scenario(self):
        """Prints the gameover scene"""
        pyxel.cls(0)
        pyxel.bltm(x=0, y=0, tm=0, u=240 * 8, v=0, w=self.screen_w, h=self.screen_h)
        pyxel.text(30, 80, f"Your Score: {constants.score}", 7)
        pyxel.text(44, 65, "GAME OVER", 15)

    def draw_hearts(self):
        """Prints on the screen the hearts (lives)"""
        pos_x = 0
        for i in range(constants.player_lives):
            pyxel.blt(pos_x, 128, 1, 0, 64, 8, 8, colkey=3)
            pos_x += 16