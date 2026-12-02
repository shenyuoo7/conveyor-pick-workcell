# Niryo Ned2 输送上料工位控制逻辑回放系统

围绕输送带上料、视觉确认与机械臂放置建立工位状态机。读取传感器及动作反馈事件，输出停带、请求检测、请求放置与复位后的启带指令序列，并给出已完成件数。

## 回放输送带与机械臂交接

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/conveyor-pick-workcell
python conveyor_cycle.py events.json
python -B -m unittest discover -s . -v
```

回放合成工位事件，连续两次到料、随后一次放置确认，清件后恢复送料且只计一件。另一组先超时再收到放置确认，工位维持故障状态，计数为零。

## 实现与文档

- [查看核心源码 · conveyor_cycle.py](project-extensions/conveyor-pick-workcell/conveyor_cycle.py)
- [机械臂指令](niryo_robot_arm_commander) · [硬件接入](niryo_robot_hardware_stack) · [仿真](niryo_robot_gazebo) · [启动配置](niryo_robot_bringup)
- [接口、输入格式与示例](project-extensions/conveyor-pick-workcell/IMPLEMENTATION.md)

## 开源组件与许可

Niryo Ned ROS 提供机械臂驱动、运动控制与仿真。 [Niryo Ned ROS 固定版本](https://github.com/NiryoRobotics/ned_ros/tree/a9f54963b81f4ac094335b3f96b0e4fa727b8b74) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
