import java.util.*;

public class FairShareTest {
  public static void main(String[] args) {
    assert FairShare.settle(FairShare.parse("A=10", "B=10")).isEmpty();
    assert FairShare.settle(FairShare.parse("A=1", "B=0", "C=0"))
        .equals(
            List.of(new FairShare.Transfer("B", "A", 33), new FairShare.Transfer("C", "A", 33)));
    for (String bad : List.of("A=0.001", "A=-10", "A=nan", "=33", "A=1e4", "B=1=2")) {
      try {
        FairShare.parse(bad);
        throw new AssertionError(bad);
      } catch (IllegalArgumentException expected) {
        assert expected.getMessage() != null;
      }
    }
    Random random = new Random(6);
    for (int i = 0; i < 300; i++) {
      Map<String, Long> net = new LinkedHashMap<>();
      int size = 1 + random.nextInt(12);
      for (int j = 0; j < size; j++) net.put("P" + j, (long) random.nextInt(5000));
      long total = net.values().stream().mapToLong(Long::longValue).sum();
      var transfers = FairShare.settle(net);
      assert transfers.size() < size;
      for (var t : transfers) {
        assert t.paise() > 0;
        net.merge(t.from(), t.paise(), Long::sum);
        net.merge(t.to(), -t.paise(), Long::sum);
      }
      int index = 0;
      for (long cost : net.values()) {
        assert cost == total / size + (index < total % size ? 1 : 0);
        index++;
      }
    }
  }
}
