from phoenix6 import CANBus
from phoenix6.hardware import TalonFX

class RobotContainer:
    def __init__(self):
        self.canBus = CANBus("canivore1")
        self.motor1 = TalonFX(1,self.canBus)
        print("Test")
        pass

    def get_auto_command(self):
        return None
