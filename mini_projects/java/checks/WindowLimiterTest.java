import java.util.*;

public class WindowLimiterTest {
  public static void main(String[] args) {
    var limiter = new WindowLimiter(10, 2);
    assert limiter.accept(0, "A");
    assert limiter.accept(0, "A");
    assert !limiter.accept(9, "A");
    assert limiter.accept(9, "B");
    assert limiter.accept(10, "A");
    assert limiter.accept(10, "A");
    assert limiter.accept(200, "C");
    assert limiter.activeClients() == 1;
    try {
      limiter.accept(199, "C");
      throw new AssertionError();
    } catch (IllegalArgumentException expected) {
      assert expected.getMessage() != null;
    }

    var reference = new HashMap<String, List<Long>>();
    var measured = new WindowLimiter(14, 3);
    var random = new Random(56);
    for (long i = 0; i < 1000; i++) {
      String client = "P" + random.nextInt(5);
      var history = reference.computeIfAbsent(client, k -> new ArrayList<>());
      long cutoff = i - 14;
      boolean allowed = history.stream().filter(t -> t > cutoff).count() < 3;
      assert measured.accept(i, client) == allowed;
      if (allowed)
        history.add(i);
    }
  }
}
