#countdown timer

import time
import os

def countdown(t):
    """
    This function takes an integer 't' (the number of seconds)
    and performs the countdown.
    """
    paused = False
    while t > 0:
        if not paused:
            mins, secs = divmod(t, 60)
            timer_format = f'{mins:02d}:{secs:02d}'
            print(timer_format, end="\r", flush=True)
            time.sleep(1)
            t -= 1
        else:
            time.sleep(0.1)
        # Check for pause/resume input
        if os.name == 'nt':
            import msvcrt
            if msvcrt.kbhit():
                key = msvcrt.getch().decode('utf-8').lower()
                if key == 'p':
                    paused = True
                    print("\nPaused. Press 'r' to resume.", end="", flush=True)
                elif key == 'r':
                    if paused:
                        paused = False
                        print("\nResumed.", end="", flush=True)
    print("TIME'S UP!")

def main():
    """
    Main function to get user input and start the timer.
    """
    print("--- Python Countdown Timer ---")
    
    try:
        seconds_input = input("Enter the time in seconds: ")

        total_seconds = int(seconds_input)

        if total_seconds <= 0:
            print("Please enter a positive number of seconds.")
        else:
            countdown(total_seconds)
            
    except ValueError:

        print("Invalid input. Please enter a valid integer.")

if __name__ == "__main__":
    main()



    