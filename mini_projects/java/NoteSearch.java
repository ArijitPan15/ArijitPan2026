import java.util.*;

/** An in-memory inverted index supporting replacement, deletion and AND queries. */
public class NoteSearch {
  private final Map<String, Set<String>> postings = new HashMap<>();
  private final Map<String, Set<String>> noteTerms = new HashMap<>();

  private static Set<String> words(String text) {
    Set<String> terms = new HashSet<>();
    for (String token : text.toLowerCase(Locale.ROOT).split("[^\\p{L}\\p{N}\\p{M}]+"))
      if (!token.isBlank())
        terms.add(token);
    return terms;
  }

  void put(String id, String text) {
    if (id.isBlank())
      throw new IllegalArgumentException("A note needs an ID.");
    Set<String> terms = words(text);
    remove(id);
    noteTerms.put(id, terms);
    for (String term : terms) postings.computeIfAbsent(term, k -> new HashSet<>()).add(id);
  }

  boolean remove(String id) {
    Set<String> old = noteTerms.remove(id);
    if (old == null)
      return false;
    for (String term : old) {
      Set<String> ids = postings.get(term);
      ids.remove(id);
      if (ids.isEmpty())
        postings.remove(term);
    }
    return true;
  }

  List<String> find(String query) {
    List<Set<String>> hits = new ArrayList<>();
    for (String word : words(query)) {
      if (!postings.containsKey(word))
        return List.of();
      hits.add(postings.get(word));
    }
    if (hits.isEmpty())
      return List.of();
    hits.sort(Comparator.comparingInt(Set::size));
    Set<String> matches = new HashSet<>(hits.get(0));
    for (int i = 1; i < hits.size() && !matches.isEmpty(); i++) matches.retainAll(hits.get(i));
    return matches.stream().sorted().toList();
  }

  public static void main(String[] args) {
    if (args.length == 0)
      args = new String[] {
          "django api", "day1=Django views", "day2=REST API with Django", "day3=Java API"};
    try {
      var index = new NoteSearch();
      for (int i = 1; i < args.length; i++) {
        int split = args[i].indexOf('=');
        if (split < 1)
          throw new IllegalArgumentException("Use a query followed by id=text arguments.");
        index.put(args[i].substring(0, split), args[i].substring(split + 1));
      }
      System.out.println("Matching notes  " + index.find(args[0]));
    } catch (IllegalArgumentException ex) {
      System.err.println(ex.getMessage());
      System.exit(2);
    }
  }
}
