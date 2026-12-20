# Twelve offline computer science labs

Each example runs on Python 3.11+ with the standard library. Start in `mini_projects`. For editable web forms, run [CampusKit](../README.md) and open [the interactive lab](http://127.0.0.1:8000/lab/). The web tables display up to 200 rows, while these commands print the full trace. None of the networking exercises send packets.

## Start in one command

Run `python -m simulations` to see the list, then choose any name. For example, `python -m simulations cpu` runs the sample workload. If you supply arguments they replace the preset. Use `python -m simulations cpu --help` to see the options. The direct module commands below also work.

Sign in to [save and compare two runs](../lab/README.md) in the Django notebook.

## Networking

| Run | What to check |
| --- | --- |
| `python -m simulations.subnets 192.0.2.73/26 --split 28` | The block starts at .64 and ends at .127. It has 62 usable addresses and splits into four /28s. |
| `python -m simulations.fragments 3000 500` | Six full packets each carry 480 bytes. The seventh carries 100. Its offset is 2880 ÷ 8 = 360. |
| `python -m simulations.routes 192.0.2.73` | Both /26 entries outrank the /24. The lab link wins because its metric is 20 instead of 40. |
| `python -m simulations vlsm` | Allocate 100, 50, 28 and 12 hosts inside a /24. The free block is 192.0.2.240/28. |
| `python -m simulations bucket` | The bucket admits 2,050 bytes. At 125 ms it has refilled 50 bytes, just enough for the next 250-byte packet. |

For a custom LAN plan use `python -m simulations vlsm 192.0.2.0/24 --lan "East 60" --lan "West 14"`. The planner sorts by block size and reserves a network and broadcast address in each LAN. The bucket starts full, refills in thousandths of a byte and discards requests it cannot admit. Try `python -m simulations bucket --capacity 100 --rate 50 --packet "0 100" --packet "500 26"`. Only 25 bytes have refilled by the second arrival.

Change the prefix to /31 without `--split` to model point-to-point addressing. The fragment calculator assumes equal header lengths in every fragment, no prior fragmentation, and a size that includes the IP header. Set `--df` to see the error when a packet cannot fit. Try your own static routes with repeated `--route "prefix link metric"` options.

## Operating systems

In the [web lab](http://127.0.0.1:8000/lab/cpu/), enter a workload once. The comparison table runs the same input under every policy for that simulator. Read the highlighted row first, then inspect the detailed trace below. For the default CPU workload, compare how SRTF and round robin affect first response time.

![CPU scheduler showing policy comparisons, round-robin statistics and execution order](../previews/cpu.png)

| Run | What to check |
| --- | --- |
| `python -m simulations.cpu rr --quantum 2` | A runs for two ticks. B and C arrive before A returns to the tail. C waits two ticks and finishes at time 5. |
| `python -m simulations.pages fifo 3` | Nine faults. Repeat with 4 frames to see ten faults on the very same sequence, an example of Belady’s anomaly. |
| `python -m simulations.disk scan 53` | The head moves up to 199, reverses and stops at 14 after a total of 331 cylinders. |
| `python -m simulations tlb` | Two translations hit the cache. Virtual address 2,048 refers to an absent page. |
| `python -m simulations waits` | P1, P2 and P3 are in a deadlock. P4 waits on the cycle. P6 can run. |

- The CPU model uses one core with no switching cost or I/O. Provide multiple `--job "ID arrival burst"` arguments. Arrival order breaks shortest-job ties. The input order breaks equal arrival ties. Try `fcfs`, `sjf`, `srtf` and `rr`. Waiting time equals finish minus arrival minus burst. Response time equals first execution minus arrival.
- The page simulator takes an optional list of non-negative page numbers after the frame count. Try `fifo`, `lru`, `clock` and `opt`. Optimal replacement is an offline comparison because it needs future references.
- The disk simulator accepts requests after the starting cylinder. Use `--direction down` to reverse the initial sweep. Try `fcfs`, `sstf`, `look`, `clook`, `scan` and `cscan`. Physical wrap distance counts. The simulation stops on the last serviced request.

- The translation lookaside buffer (TLB) caches recent virtual-to-physical mappings. Try `python -m simulations tlb --capacity 0` to disable caching. Faults leave the table unchanged.
- A process can wait on one owner in the deadlock model. Try `python -m simulations waits --wait "A B" --wait "B A" --wait "C A"`. The owner of each lock is unique. This is a snapshot of dependencies.

## Data structures and algorithms

| Run | What to check |
| --- | --- |
| `python -m simulations edits kitten sitting` | Replace k with s, replace e with i and insert g. All three operations cost one each. |
| `python -m simulations skyline 2 1 5 6 2 3` | Bars 2 and 3 make a rectangle of width 2 and height 5. Its area is 10. |

Open [Edit distance](http://127.0.0.1:8000/lab/edits/) and move the slider to follow the chosen path through the prefix matrix. The solver uses one row per source prefix and one column per target prefix. It accepts up to 64 printable Unicode code points per string.

![Edit distance walkthrough showing the current step and transformation](../previews/edits.png)

In [Largest rectangle](http://127.0.0.1:8000/lab/skyline/), the stack stores the leftmost position for each increasing height. Each entry is added and removed at most once. The algorithm runs in linear time. The web chart displays up to 60 bars and the solver accepts up to 500.

## Check the examples

Run `python -m unittest discover -s simulations -t .` to exercise the models independently of Django.
