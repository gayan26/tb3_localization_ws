import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time

class SquarePatrol(Node):
    def __init__(self):
        super().__init__('square_patrol')
        # We publish to the exact same topic the keyboard teleop uses
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        
        # Run the control loop 10 times a second
        self.timer = self.create_timer(0.1, self.timer_callback)
        
        self.state = 'FORWARD'
        self.state_start_time = time.time()
        self.side_count = 0
        
        self.get_logger().info('Starting Automated Patrol: 4-Sided Square')

    def timer_callback(self):
        msg = Twist()
        elapsed = time.time() - self.state_start_time

        if self.state == 'FORWARD':
            if elapsed < 16.0:  # Drive forward for 4 seconds d = 0.25*4 = 1m
                msg.linear.x = 0.25
                msg.angular.z = 0.0
            else:
                self.state = 'TURN'
                self.state_start_time = time.time()
                self.get_logger().info('Turning...')
                
        elif self.state == 'TURN':
            if elapsed < 3.14:  # Turn for roughly 90 degrees (at 0.5 rad/s) theta = 0.5*3.14 = 1.57 =approx 90degrees
                msg.linear.x = 0.0
                msg.angular.z = 0.5
            else:
                self.side_count += 1
                if self.side_count >= 4:
                    self.state = 'STOP'
                    self.get_logger().info('Patrol Complete. Stopping.')
                else:
                    self.state = 'FORWARD'
                    self.get_logger().info(f'Driving Forward... (Side {self.side_count + 1}/4)')
                self.state_start_time = time.time()
                
        elif self.state == 'STOP':
            msg.linear.x = 0.0
            msg.angular.z = 0.0
            # Keep publishing 0 to ensure the robot stays stopped

        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    patrol_node = SquarePatrol()
    try:
        rclpy.spin(patrol_node)
    except KeyboardInterrupt:
        pass
    finally:
        patrol_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()