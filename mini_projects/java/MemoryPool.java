import java.util.*;

/** A first-fit allocator for a simulated array of numbered memory units. */
public class MemoryPool {
  record Block(int start, int length) {}
  private final TreeMap<Integer, Integer> holes = new TreeMap<>();
  private final Map<String, Block> used = new HashMap<>();

  MemoryPool(int capacity) {
    if (capacity <= 0)
      throw new IllegalArgumentException("Capacity must be positive.");
    holes.put(0, capacity);
  }

  Optional<Block> reserve(String owner, int length) {
    if (owner.isBlank() || used.containsKey(owner) || length <= 0)
      throw new IllegalArgumentException("Use a new process name and a positive size.");
    var slot = holes.entrySet().stream().filter(e -> e.getValue() >= length).findFirst();
    if (slot.isEmpty())
      return Optional.empty();
    int start = slot.get().getKey();
    int left = holes.remove(start) - length;
    if (left > 0)
      holes.put(start + length, left);
    Block block = new Block(start, length);
    used.put(owner, block);
    return Optional.of(block);
  }

  void release(String owner) {
    Block old = used.remove(owner);
    if (old == null)
      throw new IllegalArgumentException("Unknown process: " + owner);
    int start = old.start(), size = old.length();
    var before = holes.lowerEntry(start);
    if (before != null && before.getKey() + before.getValue() == start) {
      start = before.getKey();
      size += holes.remove(start);
    }
    Integer after = holes.remove(start + size);
    if (after != null)
      size += after;
    holes.put(start, size);
  }

  SortedMap<Integer, Integer> freeBlocks() {
    return Collections.unmodifiableSortedMap(new TreeMap<>(holes));
  }

  public static void main(String[] args) {
    if (args.length == 0)
      args = new String[] {"12", "A=4", "B=4", "C=4", "-A", "-C", "D=6", "-B", "D=6"};
    try {
      var pool = new MemoryPool(Integer.parseInt(args[0]));
      for (int i = 1; i < args.length; i++) {
        String operation = args[i];
        String status = "released";
        if (operation.startsWith("-"))
          pool.release(operation.substring(1));
        else {
          String[] item = operation.split("=", -1);
          if (item.length != 2)
            throw new IllegalArgumentException("Use process=size or -process.");
          status = pool.reserve(item[0], Integer.parseInt(item[1]))
                       .map(Object::toString)
                       .orElse("no contiguous space");
        }
        System.out.println(operation + "  " + status + "  free " + pool.freeBlocks());
      }
    } catch (IllegalArgumentException ex) {
      System.err.println(ex.getMessage());
      System.exit(2);
    }
  }
}
