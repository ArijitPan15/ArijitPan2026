import java.util.List;

public class CoursePlannerTest {
  static void invalid(String... args) {
    try {
      CoursePlanner.plan(args);
      throw new AssertionError("Expected an invalid schedule");
    } catch (IllegalArgumentException expected) {
      assert !expected.getMessage().isBlank();
    }
  }
  public static void main(String[] args) {
    assert CoursePlanner.plan().isEmpty();
    assert CoursePlanner.plan("C:A,B", "B", "A", "D:C")
        .equals(List.of(List.of("A", "B"), List.of("C"), List.of("D")));
    assert CoursePlanner.plan("B:A,A", "A").size() == 2;
    invalid("A:B", "B:A", "C");
    invalid("X:Y");
    invalid("A", "A");
    invalid("A:A");
    invalid("A:");
  }
}
