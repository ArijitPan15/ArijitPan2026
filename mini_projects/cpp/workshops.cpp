#include "workshops.hpp"

#include <iostream>

#include "input.hpp"

int main(int argc, char** argv) {
  try {
    std::vector<Workshop> sessions;
    for (int i = 1; i < argc; i++) {
      auto row = input::fields(argv[i], 3);
      sessions.push_back({row[0], row[1], row[2]});
    }
    if (sessions.empty())
      sessions = {
          {9, 12, 8}, {9, 10, 5}, {10, 12, 6}, {11, 13, 4}, {12, 14, 3}};
    auto result = choose(sessions);
    std::cout << "Maximum points " << result.score << '\n';
    for (auto s : result.sessions)
      std::cout << s.start << "-" << s.end << "  " << s.points << " points\n";
  } catch (const std::exception& ex) {
    std::cerr << ex.what() << '\n';
    return 2;
  }
}
