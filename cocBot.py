import pyautogui
import time
import random
import keyboard
import os

import pyautogui
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def stopApp():
    os._exit(0)

keyboard.add_hotkey('s', stopApp)

topScreen = (1017, 49)
bottomScreen = (197, 657)
folderName = 'cocScreenshots'

GOLD_GOAL = 500000
ELIXIR_GOAL = 500000

troops = {
    1: 'edrag',
    2: 'balloon',
    3: 'mprince',
    4: 'aqueen',
    5: 'warden',
    6: 'bking',
    7: 'rage',
}

slotsPositions = {
    1: (100, 970),
    2: (275, 970),
    3: (440, 970),
    4: (600, 970),
    5: (790, 970),
    6: (960, 970),
    7: (1120, 970),
    8: (1280, 970),
    9: (1450, 970),
    10: (1620, 970),
}

def diffColor(pixel, targetColor, threshold=10):
    r, g, b = pixel
    tr, tg, tb = targetColor
    return abs(r - tr) < threshold and abs(g - tg) < threshold and abs(b - tb) < threshold

def moveAndClick(x, y, duration=0):
    pyautogui.moveTo(x, y, duration=duration)
    pyautogui.click()

def clickAttack():
    moveAndClick(100, 970)
    moveAndClick(250, 750, duration=0.5)
    moveAndClick(1610, 915, duration=0.5)

def zoomOut():
    for _ in range(20):
        pyautogui.scroll(-100)
        time.sleep(0.01)

def dragToUpperCorner():
    pyautogui.moveTo(948, 484) #line up screen script
    time.sleep(1)
    zoomOut()
    time.sleep(1)
    pyautogui.dragTo(1800, 1000, duration=1)

def placeQueen(queenSlot):
    time.sleep(1)
    moveAndClick(slotsPositions[queenSlot])
    moveAndClick(random.choice([bottomScreen, topScreen]))
    time.sleep(random.uniform(0.5, 1.5))
    moveAndClick(slotsPositions[queenSlot])

def placeHeroes(siegeSlot, MPSlot, WSlot, RCSlot):
    x1, y1 = topScreen
    x2, y2 = bottomScreen
    t=0.5
    
    for i in [siegeSlot, MPSlot, WSlot, RCSlot]:
        moveAndClick(slotsPositions[i])
        xCord = x1 + (x2 - x1) * t
        yCord = y1 + (y2 - y1) * t
        moveAndClick(xCord, yCord)
        if i == RCSlot:
            time.sleep(random.uniform(0.5, 1.5))
            moveAndClick(slotsPositions[i])
        time.sleep(random.uniform(0.25, 0.5))

def placeDragons(dragonSlot, queenSlot):
    moveAndClick(slotsPositions[dragonSlot])
    x1, y1 = bottomScreen
    x2, y2 = topScreen
    
    moveAndClick(bottomScreen)
    time.sleep(random.uniform(0.5, 1))
    moveAndClick(topScreen)
    
    placeQueen(queenSlot)
    time.sleep(random.uniform(15, 20))
    moveAndClick(slotsPositions[dragonSlot])
    
    t=0.3
    for i in range(9):
        xCord = x1 + (x2 - x1) * t
        yCord = y1 + (y2 - y1) * t
        moveAndClick(xCord, yCord)
        t+=0.05

def placeSpell(slot):
    moveAndClick(slotsPositions[slot])
    moveAndClick(693, 631)
    moveAndClick(877, 476)
    moveAndClick(1043, 345)
    time.sleep(random.uniform(5,10))
    moveAndClick(914, 644)
    moveAndClick(1043, 521)

def waitForBaseToLoad():
    lightRed = (245, 94, 94)
    darkRed = (202, 13, 13)
    lightOrange = (251, 190, 58)
    darkOrange = (226, 85, 16)
    
    while True:
        # Boton de terminar batalla
        pixel0 = pyautogui.pixel(43, 789)
        pixel1 = pyautogui.pixel(185, 789)
        pixel2 = pyautogui.pixel(48, 810)
        pixel3 = pyautogui.pixel(184, 810)
        
        # Boton de siguiente
        pixel4 = pyautogui.pixel(1676, 789)
        pixel5 = pyautogui.pixel(1784, 716)
        pixel6 = pyautogui.pixel(1894, 789)
        
        # 2 en el timer de 2x segundos
        pixel7 = pyautogui.pixel(927, 72)
        
        if (diffColor(pixel0, lightRed) and diffColor(pixel1, lightRed) and diffColor(pixel2, darkRed) and
            diffColor(pixel3, darkRed) and diffColor(pixel4, darkOrange) and diffColor(pixel5, lightOrange) and
            diffColor(pixel6, darkOrange) and diffColor(pixel7, (255, 255, 255))):
            time.sleep(random.uniform(0.5, 1))
            print("Base loaded!")
            return True
        time.sleep(0.25)

def findBaseWithEnoughLoot(goldThreshold, elixirThreshold):
    goldRegion    = (75, 123, 220-75, 160-123)
    elixirRegion  = (75, 170, 220-75, 206-170)
    while True:
        waitForBaseToLoad()
        goldImg = pyautogui.screenshot(region=goldRegion)
        elixirImg = pyautogui.screenshot(region=elixirRegion)
        goldImg = goldImg.resize((goldImg.width * 2, goldImg.height * 2))
        elixirImg = elixirImg.resize((elixirImg.width * 2, elixirImg.height * 2))

        goldText = pytesseract.image_to_string(goldImg)
        elixirText = pytesseract.image_to_string(elixirImg)

        goldText = ''.join(filter(str.isdigit, goldText))
        elixirText = ''.join(filter(str.isdigit, elixirText))

        try:
            goldAmount = int(goldText)
            elixirAmount = int(elixirText)
        except Exception as e:
            goldAmount = -1
        
        if goldAmount >= goldThreshold and elixirAmount >= elixirThreshold:
            print(f"Botín suficiente: ({goldAmount}, {elixirAmount}) Iniciando ataque...")
            return
        else:
            print("Botín insuficiente, buscando otra base...")
            time.sleep(random.uniform(0.1, 1))
            moveAndClick(1779, 761)

def waitForAttackToFinish():
    while True:
        pixel1 = pyautogui.pixel(1047, 901) # light green icon
        pixel2 = pyautogui.pixel(961, 958)  # dark green icon
        pixel3 = pyautogui.pixel(950, 921)  # button text color
        pixel4 = pyautogui.pixel(647, 346)  # shadow on ribbon
        pixel5 = pyautogui.pixel(315, 590) # Archer icon
        pixel6 = pyautogui.pixel(1685, 445) # wizard icon
        pixel7 = pyautogui.pixel(179, 813) # end fight icon
        
        if (diffColor(pixel1, (219, 248, 127)) and diffColor(pixel2, (112, 187, 29)) and
            diffColor(pixel3, (255, 255, 255)) and diffColor(pixel4, (82, 50, 16)) and
            diffColor(pixel5, (0, 0, 0)) and diffColor(pixel6, (0, 0, 0)) and not diffColor(pixel7, (210, 13, 13))):
            print("Attack finished! Saving screenshot...")
            img = pyautogui.screenshot()
            img.save(os.path.join(folderName, f'attack_{int(time.time())}.jpg'))
            return
        print("Not finished yet...")
        time.sleep(5)

def goHome():
    moveAndClick(960, 920)
    time.sleep(5)

def main():
    time.sleep(5)
    while True:
        print("Starting attack...")
        clickAttack()
        
        findBaseWithEnoughLoot(GOLD_GOAL, ELIXIR_GOAL)
        
        print('Scrolling to line up screen...')
        dragToUpperCorner()
        
        print('Placing dragons...')
        placeDragons(1, 4)
        time.sleep(0.5)
        
        print('Placing heroes and siege machine...')
        placeHeroes(2, 3, 5, 6)
        time.sleep(3)
        
        print('Placing rage spells...')
        placeSpell(7)
        
        print('Waiting for attack to finish...')
        waitForAttackToFinish()
            
        print('Going home...', '\n')
        goHome()
    
if __name__ == "__main__":
    main()