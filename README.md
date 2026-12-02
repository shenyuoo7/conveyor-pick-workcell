# Niryo Ned2 输送上料工位控制逻辑回放系统

围绕输送带上料、视觉确认与机械臂放置建立工位状态机。读取传感器及动作反馈事件，输出停带、请求检测、请求放置与复位后的启带指令序列，并给出已完成件数。

**[查看核心源码 · `conveyor_cycle.py`](conveyor_cycle.py)**

[test_portfolio.py](test_portfolio.py) · [events.json](events.json)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python conveyor_cycle.py events.json
python -B -m unittest discover -s . -v
```

## 验证范围

回放合成工位事件，连续两次到料、随后一次放置确认，清件后恢复送料且只计一件。另一组先超时再收到放置确认，工位维持故障状态，计数为零。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 ned_ros。[来源与对应版本](UPSTREAM.md)
