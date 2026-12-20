# Six offline computer science labs

Each example runs on Python 3.11+ with the standard library. Start in `mini_projects`. For editable web forms, run [CampusKit](../README.md) and open [the interactive lab](http://127.0.0.1:8000/lab/). The web tables display up to 200 rows, while these commands print the full trace. None of the networking exercises send packets.

## Networking

| Run | What to check |
| --- | --- |
| `python -m simulations.subnets 192.0.2.73/26 --split 28` | The block starts at .64 and ends at .127. It has 62 usable addresses and splits into four /28s. |
| `python -m simulations.fragments 3000 500` | Six full packets each carry 480 bytes. The seventh carries 100. Its offset is 2880 ÷ 8 = 360. |
| `python -m simulations.routes 192.0.2.73` | Both /26 entries outrank the /24. The lab link wins because its metric is 20 instead of 40. |

Change the prefix to /31 without `--split` to model point-to-point addressing. The fragment calculator assumes equal header lengths in every fragment, no prior fragmentation, and a size that includes the IP header. Set `--df` to see the error when a packet cannot fit. Try your own static routes with repeated `--route "prefix link metric"` options.

## Operating systems

In the [web lab](http://127.0.0.1:8000/lab/cpu/), enter a workload once. The comparison table runs the same input under every policy for that simulator. Read the highlighted row first, then inspect the detailed trace below. For the default CPU workload, compare how SRTF and round robin affect first response time.

![CPU scheduler showing policy comparisons, round-robin statistics and execution order](../previews/cpu.png)

| Run | What to check |
| --- | --- |
| `python -m simulations.cpu rr --quantum 2` | A runs for two ticks. B and C arrive before A returns to the tail. C waits two ticks and finishes at time 5. |
| `python -m simulations.pages fifo 3` | Nine faults. Repeat with 4 frames to see ten faults on the very same sequence, an example of Belady’s anomaly. |
| `python -m simulations.disk scan 53` | The head moves up to 199, reverses and stops at 14 after a total of 331 cylinders. |

- The CPU model uses one core with no switching cost or I/O. Provide multiple `--job "ID arrival burst"` arguments. Arrival order breaks shortest-job ties. The input order breaks equal arrival ties. Try `fcfs`, `sjf`, `srtf` and `rr`. Waiting time equals finish minus arrival minus burst. Response time equals first execution minus arrival.
- The page simulator takes an optional list of non-negative page numbers after the frame count. Try `fifo`, `lru`, `clock` and `opt`. Optimal replacement is an offline comparison because it needs future references.
- The disk simulator accepts requests after the starting cylinder. Use `--direction down` to reverse the initial sweep. Try `fcfs`, `sstf`, `look`, `clook`, `scan` and `cscan`. Physical wrap distance counts. The simulation stops on the last serviced request.

Run `python -m unittest discover -s simulations -t .` to exercise the models independently of Django.
