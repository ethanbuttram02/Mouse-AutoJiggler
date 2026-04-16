from random import randint
from mouse import move, get_position
from threading import Lock, Event
from keyboard import add_hotkey

running = True
lock = Lock()
shutdown_event = Event()

def toggleRunning():
    global running
    with lock:
        running = not running
        print("Running") if running else print("Paused")

def turnOff():  # set the internal event flag
    shutdown_event.set()

def theJiggle():
    print("F8 to start/stop \nF9 to close \nRunning")
    print("Default setting is Run on startup")
    add_hotkey("F8", toggleRunning) # F8 pauses the program
    add_hotkey("F9", turnOff)       # F9 closes the program

    while not shutdown_event.is_set():  # turn off signal is not set, run the program
        with lock:  # has the lock, gives it up when needed
            if running:
                (x, y) = get_position()   # call position once
                
        if running:
            for i in range(10): 
                newX, newY = x + randint(-200, 200), y + randint(-200, 200)   # get new random mouse positions
                move(newX, newY, True, 0.05)    # move the mouse

        waitTime = randint(200, 300)   # random wait time
        print("Moving your mouse again in %d seconds" % waitTime)   # inform user
        shutdown_event.wait(waitTime)
        
if __name__ == "__main__":
    theJiggle()