from wpilib import TimedRobot, DataLogManager, DriverStation, report_error
from commands2 import Command, CommandScheduler
from RobotContainer import RobotContainer

class Robot(TimedRobot):
    m_autonomousCommand: Command
    m_robotContainer: RobotContainer

    def __init__(self):
        super().__init__()
        self.m_robotContainer = RobotContainer()
        DataLogManager.start()
        DriverStation.start_data_log(DataLogManager.get_log())

    def robot_periodic(self):
        try:
            CommandScheduler.get_instance().run()
        except Exception as e:
            report_error(f"Got Error from Command Scheduler: {e}", True)

    def autonomous_init(self):
        self.m_autonomousCommand = self.m_robotContainer.get_auto_command()
        if self.m_autonomousCommand:
            CommandScheduler.get_instance().schedule(self.m_autonomousCommand)

    def autonomous_exit(self):
        if self.m_autonomousCommand:
            self.m_autonomousCommand.cancel()
       