import java.math.BigDecimal;
import java.util.*;

/** Settle a group bill using integer paise. Participants appear in input order. */
public class FairShare {
  record Transfer(String from, String to, long paise) {}
  record Balance(String person, long paise) {}

  static Map<String, Long> parse(String... entries) {
    Map<String, Long> paid = new LinkedHashMap<>();
    for (String entry : entries) {
      String[] data = entry.split("=", -1);
      if (data.length != 2 || data[0].isBlank() || !data[1].matches("[0-9]{1,10}([.][0-9]{1,2})?"))
        throw new IllegalArgumentException("Enter name=amount, for example Neel=42.50");
      long paise = new BigDecimal(data[1]).movePointRight(2).longValueExact();
      if (paid.putIfAbsent(data[0], paise) != null)
        throw new IllegalArgumentException("Use each name once.");
    }
    return paid;
  }

  static List<Transfer> settle(Map<String, Long> paid) {
    if (paid.isEmpty())
      throw new IllegalArgumentException("Provide at least one participant.");
    long total = 0;
    for (long value : paid.values()) {
      if (value < 0)
        throw new IllegalArgumentException("Payment cannot be negative.");
      total = Math.addExact(total, value);
    }
    long base = total / paid.size();
    long extras = total % paid.size();
    var debtors = new ArrayDeque<Balance>();
    var creditors = new ArrayDeque<Balance>();
    for (var e : paid.entrySet()) {
      // Assign at most one leftover paisa per participant.
      long share = base + (extras > 0 ? 1 : 0);
      if (extras > 0)
        extras--;
      long delta = e.getValue() - share;
      if (delta < 0)
        debtors.add(new Balance(e.getKey(), -delta));
      if (delta > 0)
        creditors.add(new Balance(e.getKey(), delta));
    }
    var result = new ArrayList<Transfer>();
    while (!debtors.isEmpty()) {
      Balance from = debtors.remove(), to = creditors.remove();
      long amount = Math.min(from.paise(), to.paise());
      result.add(new Transfer(from.person(), to.person(), amount));
      if (amount < from.paise())
        debtors.addFirst(new Balance(from.person(), from.paise() - amount));
      if (amount < to.paise())
        creditors.addFirst(new Balance(to.person(), to.paise() - amount));
    }
    return result;
  }

  public static void main(String[] args) {
    if (args.length == 0)
      args = new String[] {"Mira=100", "Dev=20.50", "Neel=0"};
    try {
      var transfers = settle(parse(args));
      if (transfers.isEmpty())
        System.out.println("All settled");
      for (var t : transfers)
        System.out.println(t.from() + " pays " + t.to() + " INR "
            + BigDecimal.valueOf(t.paise(), 2).toPlainString());
    } catch (IllegalArgumentException | ArithmeticException error) {
      System.err.println(error.getMessage());
      System.exit(2);
    }
  }
}
