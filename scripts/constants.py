"""""Constant module to store predefined variables that will be called during the game"""""
#the constants should be written in capital letters
#Set the dimension of the screen
screen_w = 128
screen_h = 128
#Set the dimensions of the sprite
sprite_w = 16
sprite_h = 16
#boolean variable that turns to False if the player is killed
player_is_alive = True
player_lives = 3
#the scores are initialized to zero
score = 0
run_score = 0


#We have to create list methods that work with lists as input. This way we can keep track of
#the enemies, bullets and other elements that are created(updated) and killed(removed)
def update_and_remove(list):
    """""method to update elements of a list when they are created and to remove those elements
    once they are killed"""""
    for counter in range(len(list) - 1, -1, -1):
        if list[counter].is_alive:
            list[counter].update()
        else:
            del (list[counter])

def draw_list(list):
    """method to plot every element of the list"""
    for element in range(len(list)):
        list[element].draw()


