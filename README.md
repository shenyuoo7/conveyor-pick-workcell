# Niryo Ned2 输送上料工位控制逻辑回放系统

围绕输送带上料、视觉确认与机械臂放置建立工位状态机。读取传感器及动作反馈事件，输出停带、请求检测、请求放置与复位后的启带指令序列，并给出已完成件数。

## 系统源码

系统采用 [ned_ros](https://github.com/NiryoRobotics/ned_ros/tree/a9f54963b81f4ac094335b3f96b0e4fa727b8b74) 的源码快照，点击下列目录或文件即可查看实现。

- [机械臂指令](niryo_robot_arm_commander)
- [硬件接入](niryo_robot_hardware_stack)
- [仿真](niryo_robot_gazebo)
- [启动配置](niryo_robot_bringup)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `conveyor_cycle.py`](project-extensions/conveyor-pick-workcell/conveyor_cycle.py)**

[扩展说明、输入样例及运行步骤](project-extensions/conveyor-pick-workcell/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/conveyor-pick-workcell`。

板级库或第三方依赖按原工程的 `.gitmodules` 固定版本，按构建说明初始化相应子模块。

