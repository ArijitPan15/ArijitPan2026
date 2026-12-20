import java.util.Map;
public class MemoryPoolTest {
  public static void main(String[] args) {
    var pool = new MemoryPool(12);
    assert pool.reserve("a", 4).orElseThrow().start() == 0;
    assert pool.reserve("b", 4).orElseThrow().start() == 4;
    assert pool.reserve("c", 4).orElseThrow().start() == 8;
    assert pool.freeBlocks().isEmpty();
    pool.release("c");
    pool.release("a");
    assert pool.freeBlocks().equals(Map.of(0, 4, 8, 4));
    assert pool.reserve("d", 6).isEmpty();
    pool.release("b");
    assert pool.freeBlocks().equals(Map.of(0, 12));
    assert pool.reserve("d", 6).orElseThrow().start() == 0;
    try {
      pool.reserve("d", 1);
      throw new AssertionError();
    } catch (IllegalArgumentException expected) {
      assert pool.freeBlocks().equals(Map.of(6, 6));
    }
    pool.release("d");
    assert pool.reserve("e", 12).isPresent();
  }
}
