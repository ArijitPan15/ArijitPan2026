import java.util.List;
public class NoteSearchTest {
  public static void main(String[] args) {
    var index = new NoteSearch();
    index.put("b", "Python, Django! Django.");
    index.put("a", "Python loops");
    index.put("c", "বাংলা বই");
    assert index.find("PYTHON").equals(List.of("a", "b"));
    assert index.find("django PYTHON django").equals(List.of("b"));
    assert index.find("loops django").isEmpty();
    assert index.find("বই").equals(List.of("c"));
    assert index.find("---").isEmpty();
    index.put("a", "Java");
    assert index.find("python").equals(List.of("b"));
    assert index.find("loops").isEmpty();
    assert index.remove("b");
    assert !index.remove("b");
    assert index.find("python").isEmpty();
  }
}
