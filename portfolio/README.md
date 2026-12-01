# conveyor_cycle

Run the deterministic event replay from the repo root.

```bash
python portfolio/conveyor_cycle.py portfolio/events.json
python -B -m unittest discover -s portfolio -v
```

The event and intent vocabulary follows the sequence in the Niryo conveyor example and its Python wrapper's `control_conveyor`, `vision_pick`, and `place` entry points. A sensor adapter would provide `present` and `clear`. A downstream verifier would supply `place_verified` separately from the wrapper command. The tool emits intent strings and uses synthetic events. It does not connect to an actuator or implement a hardware interlock.

Upstream contract reference: [niryo_robot_python_ros_wrapper 的 vision_pick、place、control_conveyor 接口及官方输送带示例](https://github.com/NiryoRobotics/ned_ros/tree/a9f54963b81f4ac094335b3f96b0e4fa727b8b74).
