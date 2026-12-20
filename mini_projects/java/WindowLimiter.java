import java.util.*;

/** Replay timestamped API events locally, using one exact sliding window per client. */
public class WindowLimiter {
  record Event(long time, String client) {}
  private final long window;
  private final int limit;
  private long last = -1;
  private final Deque<Event> active = new ArrayDeque<>();
  private final Map<String, Integer> counts = new HashMap<>();

  WindowLimiter(long window, int limit) {
    if (window < 1 || limit < 1)
      throw new IllegalArgumentException("Window and request limit must be positive.");
    this.window = window;
    this.limit = limit;
  }

  boolean accept(long time, String client) {
    if (time < 0 || time < last || client.isBlank())
      throw new IllegalArgumentException(
          "Use increasing or equal nonnegative times and a client ID.");
    last = time;
    // Timestamps on the left edge expire. Rejections never extend a window.
    while (!active.isEmpty() && time - active.getFirst().time() >= window) {
      String expired = active.removeFirst().client();
      counts.computeIfPresent(expired, (k, n) -> n == 1 ? null : n - 1);
    }
    if (counts.getOrDefault(client, 0) >= limit)
      return false;
    active.addLast(new Event(time, client));
    counts.merge(client, 1, Integer::sum);
    return true;
  }

  int activeClients() {
    return counts.size();
  }

  public static void main(String[] args) {
    if (args.length == 0)
      args = new String[] {"10", "2", "0:a", "1:a", "2:a", "2:b", "10:a"};
    try {
      if (args.length < 3)
        throw new IllegalArgumentException("Use window limit time:client ...");
      var limiter = new WindowLimiter(Long.parseLong(args[0]), Integer.parseInt(args[1]));
      for (int i = 2; i < args.length; i++) {
        String[] item = args[i].split(":", 2);
        if (item.length != 2)
          throw new IllegalArgumentException("Use time:client events.");
        boolean ok = limiter.accept(Long.parseLong(item[0]), item[1]);
        System.out.println(args[i] + (ok ? "  allowed" : "  limited"));
      }
    } catch (IllegalArgumentException ex) {
      System.err.println(ex.getMessage());
      System.exit(2);
    }
  }
}
