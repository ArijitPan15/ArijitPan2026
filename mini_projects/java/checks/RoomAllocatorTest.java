import java.util.*;

public class RoomAllocatorTest {
  public static void main(String[] args) {
    assert RoomAllocator.allocate(List.of()).rooms() == 0;
    var demo =
        List.of("20-30", "5-10", "10-20").stream().map(RoomAllocator.Meeting::parse).toList();
    assert RoomAllocator.allocate(demo).rooms() == 1;
    try {
      RoomAllocator.Meeting.parse("40-40");
      throw new AssertionError();
    } catch (IllegalArgumentException expected) {
      assert expected.getMessage() != null;
    }
    Random random = new Random(8);
    for (int run = 0; run < 150; run++) {
      var events = new ArrayList<RoomAllocator.Meeting>();
      int[] overlap = new int[100];
      for (int i = 0; i < 20; i++) {
        int start = random.nextInt(70);
        int end = start + 1 + random.nextInt(30);
        events.add(new RoomAllocator.Meeting(start, end));
        for (int tick = start; tick < end; tick++) overlap[tick]++;
      }
      var result = RoomAllocator.allocate(events);
      assert result.rooms() == Arrays.stream(overlap).max().orElseThrow();
      for (int i = 0; i < events.size(); i++) {
        var x = events.get(i);
        for (int j = 0; j < i; j++) {
          var y = events.get(j);
          if (result.assigned()[i] == result.assigned()[j])
            assert x.end() <= y.start() || y.end() <= x.start();
        }
      }
    }
  }
}
