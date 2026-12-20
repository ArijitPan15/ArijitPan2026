# Java mini-projects

Use a JDK with Java 17 or newer. These programs use only standard classes, so you can run a source file directly. Start inside `mini_projects/java`. Omit the arguments to see each built-in demonstration.

| Project | Command | Approach and expected result |
| --- | --- | --- |
| [Course planner](CoursePlanner.java) | `java CoursePlanner.java Python Math DSA:Math,Python Web:Python` | Layered topological sorting. DSA and Web are both available in term 2. Every prerequisite must be declared. |
| [Classroom allocator](RoomAllocator.java) | `java RoomAllocator.java 540-600 570-630 600-660` | Two heaps allocate two rooms. Times are minutes after midnight. An ending class frees its room immediately. |
| [Shared bill](FairShare.java) | `java FairShare.java A=1 B=0 C=0` | B and C each pay A ₹0.33. Participants in input order take the remaining paisa each until the remainder runs out. |
| [Note search](NoteSearch.java) | `java NoteSearch.java "os memory" "n1=OS memory" "n2=OS scheduling"` | A word-to-document index intersects the shortest posting lists first. Only n1 matches all query words. |
| [Rate limiter](WindowLimiter.java) | `java WindowLimiter.java 10 2 0:a 1:a 2:a 2:b 10:a` | A deque tracks accepted events. The third request from a is limited, and the one at tick 10 is allowed. |
| [Memory allocator](MemoryPool.java) | `java MemoryPool.java 12 A=4 B=4 C=4 -A -C D=6 -B D=6` | An ordered map stores free ranges as start and length. The first request for D fails despite eight free units. Releasing B joins both gaps. |

## How to reason about the code

- **Course planner.** With V courses and E prerequisite links, building the graph takes O(V + E) expected time. Sorting within terms adds at most O(V log V). A cycle leaves some courses without a term.
- **Classroom allocator.** At any instant the number of simultaneous lectures is a lower bound on the rooms needed. The program opens a new room only if all are occupied, so it attains that bound in O(n log n) time.
- **Shared bill.** Each transfer clears at least one balance. The algorithm makes at most n − 1 transfers and uses O(n) space. It does not optimize the number of transfers.
- **Note search.** Updating a note removes its old terms first. Search uses exact words with case folded using the root locale. Results are sorted by note ID.
- **Rate limiter.** Each accepted event enters and leaves the deque once. With non-decreasing timestamps the expected amortized cost is O(1) per event. This is a single-process simulation.
- **Memory allocator.** First fit scans free ranges in address order. Release merges adjacent holes using ordered-map lookups. Fragmentation can prevent a large allocation even when total free space is sufficient.

Use assertions when running [checks](checks). For one project, create a `build` directory, then run `javac -d build CoursePlanner.java checks/CoursePlannerTest.java` and `java -ea -cp build CoursePlannerTest`. A successful run exits without output.
