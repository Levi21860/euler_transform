#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
import numpy as np
import math
class EulerToTransformationNode(Node):
    def __init__(self):
        super().__init__('euler_transformation_node')
        self.get_logger().info('Enter 3 angles (in degrees):')
        angle1 = float(input("Angle 1: "))
        angle2 = float(input("Angle 2: "))
        angle3 = float(input("Angle 3: "))
        a1 = math.radians(angle1)
        a2 = math.radians(angle2)
        a3 = math.radians(angle3)
        matrix = np.array([
            [math.cos(a2)*math.cos(a3),                                           -(math.sin(a3)*math.cos(a2)),                                           math.sin(a2)],
            [(math.sin(a3)*math.cos(a1))+(math.sin(a1)*math.cos(a3)*math.sin(a2)), (math.cos(a3)*math.cos(a1))-(math.sin(a1)*math.sin(a2)*math.sin(a3)),-(math.sin(a1)*math.cos(a2))],
            [(math.sin(a3)*math.sin(a1))-(math.cos(a1)*math.cos(a3)*math.sin(a2)), (math.sin(a1)*math.cos(a3))+(math.cos(a1)*math.sin(a3)*math.sin(a2)), math.cos(a1)*math.cos(a2)]
        ])
        np.set_printoptions(formatter={'float_kind': lambda x: f"{x:.3f}"})
        self.get_logger().info(f"\nTransformation Matrix:\n{matrix}")
        matrix1 = np.array([
            [math.cos(a2)*math.cos(a3), (math.sin(a3)*math.cos(a1))+(math.sin(a1)*math.cos(a3)*math.sin(a2))                                          , (math.sin(a3)*math.sin(a1))-(math.cos(a1)*math.cos(a3)*math.sin(a2)),                                         ],
            [-(math.sin(a3)*math.cos(a2)), (math.cos(a3)*math.cos(a1))-(math.sin(a1)*math.sin(a2)*math.sin(a3)),(math.sin(a1)*math.cos(a3))+(math.cos(a1)*math.sin(a3)*math.sin(a2))],
            [math.sin(a2), -(math.sin(a1)*math.cos(a2)), math.cos(a1)*math.cos(a2)]
        ])
        self.get_logger().info("Enter 3 vectors (x y z for each):")
        x1 = list(map(float, input("Enter vector 1 (x1 y1 z1): ").split()))
        x2 = list(map(float, input("Enter vector 2 (x2 y2 z2): ").split()))
        x3 = list(map(float, input("Enter vector 3 (x3 y3 z3): ").split()))
        x1 = np.array(x1)
        x2 = np.array(x2)
        x3 = np.array(x3)
        M = np.column_stack((x1, x2, x3))
        final_vectors = matrix1 @ M
        print("\nFinal vector 1:", final_vectors[:, 0])
        print("Final vector 2:", final_vectors[:, 1])
        print("Final vector 3:", final_vectors[:, 2])
def main(args=None):
    rclpy.init(args=args)
    node = EulerToTransformationNode()
    rclpy.spin_once(node, timeout_sec=1)  
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()


        

        
        



        

        

        


