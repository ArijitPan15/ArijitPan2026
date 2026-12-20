import java.util.*;

/** Assign half-open class intervals to the minimum number of rooms. */
public class RoomAllocator {
  record Meeting(int start, int end) {
    Meeting {
      if (start < 0 || start >= end || end > 1440)
        throw new IllegalArgumentException(
            "Use start-end minutes in one day, starting before ending.");
    }
    static Meeting parse(String text) {
      String[] time = text.split("-", -1);
      if (time.length != 2)
        throw new IllegalArgumentException("Expected start-end.");
      return new Meeting(Integer.parseInt(time[0]), Integer.parseInt(time[1]));
    }
  }
  record Busy(int end, int room) {}
  record Plan(int rooms, int[] assigned) {}

  static Plan allocate(List<Meeting> meetings) {
    Integer[] order = new Integer[meetings.size()];
    for (int i = 0; i < order.length; i++) order[i] = i;
    Arrays.sort(order, Comparator.comparingInt(i -> meetings.get(i).start()));
    var occupied =
        new PriorityQueue<>(Comparator.comparingInt(Busy::end).thenComparingInt(Busy::room));
    var free = new PriorityQueue<Integer>();
    int[] rooms = new int[order.length];
    int count = 0;
    for (int i : order) {
      var m = meetings.get(i);
      while (!occupied.isEmpty() && occupied.peek().end() <= m.start())
        free.add(occupied.remove().room());
      // If all existing rooms are busy, overlapping classes force a new one.
      rooms[i] = free.isEmpty() ? ++count : free.remove();
      occupied.add(new Busy(m.end(), rooms[i]));
    }
    return new Plan(count, rooms);
  }

  public static void main(String[] args) {
    if (args.length == 0)
      args = new String[] {"540-600", "570-630", "600-660", "660-690"};
    try {
      var meetings = Arrays.stream(args).map(Meeting::parse).toList();
      Plan plan = allocate(meetings);
      System.out.println("Rooms needed  " + plan.rooms());
      for (int i = 0; i < args.length; i++)
        System.out.println(args[i] + "  room " + plan.assigned()[i]);
    } catch (IllegalArgumentException ex) {
      System.err.println(ex.getMessage());
      System.exit(2);
    }
  }
}
