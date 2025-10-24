from command import Command
from teleop import Teleop
from auto import Auto
from dig import Dig
from dump import Dump
from drive_auto import DriveAuto

states = {'disabled': Command(), 'teleop': Teleop(), 'auto': Auto(), 'dig': Dig(), 'dump': Dump(), 'drive_auto': DriveAuto()}
current_state = 'disabled'
def set_state(new_state: str):
    global current_state
    if current_state == new_state:
        return
    states[current_state].end()
    current_state = new_state
    states[current_state].initialize()

# TODO: Implement actual enabled check
def enabled():
    return True
def cancel_button_pressed():
    return False

def main():
    while True:
        if cancel_button_pressed():
            set_state('teleop')
        if not enabled():
            set_state('disabled')
        if current_state == 'disabled':
            if enabled():
                set_state('teleop')
        elif current_state == 'teleop':
            # TODO: Button commands to switch states
            pass
        else:
            if states[current_state].isFinished():
                set_state('teleop')
        states[current_state].execute()

if __name__ == "__main__":
    main()