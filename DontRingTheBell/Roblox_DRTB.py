from pyautogui import *
import keyboard
import pyautogui
import time
import win32api, win32con
import random

# position of cursor
x_games = 954
y_games = 491
# x_gold = 890
# y_gold = 1015
# x_red = 1004
# y_red = 621

    
# Target Pixel Color
target_color = (240, 77, 77)

# target_join = ( 235,  235, 235)
# target_no = (162,   9,   6)

# def click(x,y):
#     win32api.SetCursorPos((x,y))
#     win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0) 
#     time.sleep(0.1) 
#     win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)

print("=====PROGRAM STARTED=====")
while not keyboard.is_pressed('p'):
    current_color = pyautogui.pixel(x_games, y_games)
    # menu_color = pyautogui.pixel(x_gold, y_gold)
    # no_color = pyautogui.pixel(x_red, y_red)
    rand = random.uniform(2,5)
        
    if current_color == target_color:
        keyboard.press_and_release('e')
        time.sleep(rand)  
        keyboard.press_and_release('q')

    # if no_color == target_no:
    #     pyautogui.moveTo(x_red, y_red, duration=0.25)

    #     for y in range(2):
    #         pyautogui.moveRel(10, 0, duration=0.01)
        
    #     pyautogui.click()

    # if menu_color == target_join:
    #     pyautogui.moveTo(x_gold, y_gold, duration=0.2)
    #     time.sleep(0.5)
    #     keyboard.press_and_release('esc')
    #     time.sleep(0.5)
    #     keyboard.press_and_release('esc')
    #     time.sleep(0.5)
    #     pyautogui.click(x_gold, y_gold)

    time.sleep(0.1)

print("=====PROGRAM STOPPED=====")