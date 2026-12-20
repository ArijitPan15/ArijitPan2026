#include "mentors.hpp"

#include <iostream>

#include "input.hpp"

int main(int argc, char** argv) {
  try {
    int students = 4, mentors = 3;
    std::vector<std::pair<int, int>> edges = {{0, 0}, {0, 1}, {1, 0},
                                              {2, 1}, {2, 2}, {3, 2}};
    if (argc > 1) {
      if (argc < 3)
        throw std::invalid_argument(
            "Use applicant and mentor counts, then applicant,mentor pairs");
      students = input::number(argv[1]);
      mentors = input::number(argv[2]);
      edges.clear();
      for (int i = 3; i < argc; i++) {
        auto pair = input::fields(argv[i], 2);
        edges.emplace_back(pair[0], pair[1]);
      }
    }
    auto matches = MentorMatcher().assign(students, mentors, edges);
    for (int i = 0; i < students; i++)
      std::cout << "Applicant " << i << "  "
                << (matches[i] < 0 ? "unmatched"
                                   : "mentor " + std::to_string(matches[i]))
                << '\n';
  } catch (const std::exception& ex) {
    std::cerr << ex.what() << '\n';
    return 2;
  }
}
