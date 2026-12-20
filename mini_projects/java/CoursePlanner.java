import java.util.*;

/** Earliest semester for each course with unlimited seats and no credit cap. */
public class CoursePlanner {
  static List<List<String>> plan(String... specs) {
    Map<String, Set<String>> required = new HashMap<>();
    for (String spec : specs) {
      String[] fields = spec.split(":", -1);
      if (fields.length > 2 || fields[0].isBlank() || required.containsKey(fields[0]))
        throw new IllegalArgumentException("Invalid or repeated course: " + spec);
      Set<String> deps = new HashSet<>();
      if (fields.length == 2)
        deps.addAll(Arrays.asList(fields[1].split(",", -1)));
      required.put(fields[0], deps);
    }
    Map<String, List<String>> next = new HashMap<>();
    Map<String, Integer> counts = new HashMap<>();
    List<String> ready = new ArrayList<>();
    for (var entry : required.entrySet()) {
      String course = entry.getKey();
      counts.put(course, entry.getValue().size());
      if (entry.getValue().isEmpty())
        ready.add(course);
      for (String dependency : entry.getValue()) {
        if (!required.containsKey(dependency))
          throw new IllegalArgumentException(
              "Missing prerequisite for " + course + ": " + dependency);
        next.computeIfAbsent(dependency, k -> new ArrayList<>()).add(course);
      }
    }
    List<List<String>> terms = new ArrayList<>();
    int planned = 0;
    while (!ready.isEmpty()) {
      // A course unlocked this term only becomes eligible next term.
      Collections.sort(ready);
      terms.add(List.copyOf(ready));
      planned += ready.size();
      List<String> unlocked = new ArrayList<>();
      for (String course : ready)
        for (String child : next.getOrDefault(course, List.of()))
          if (counts.merge(child, -1, Integer::sum) == 0)
            unlocked.add(child);
      ready = unlocked;
    }
    if (planned != required.size())
      throw new IllegalArgumentException("A prerequisite cycle prevents a complete schedule.");
    return terms;
  }

  public static void main(String[] args) {
    String[] demo = {
        "Python", "Math", "DSA:Python,Math", "Databases:Python", "Backend:Databases,DSA"};
    try {
      int semester = 1;
      for (List<String> courses : plan(args.length == 0 ? demo : args))
        System.out.println("Term " + semester++ + "  " + String.join(", ", courses));
    } catch (IllegalArgumentException error) {
      System.err.println(error.getMessage());
      System.exit(2);
    }
  }
}
