#include "banker.hpp"

#include <iostream>

#include "input.hpp"

int main(int argc, char** argv) {
  try {
    std::vector<int> available = {3, 3, 2};
    std::vector<Process> tasks = {{{0, 1, 0}, {7, 5, 3}},
                                  {{2, 0, 0}, {3, 2, 2}},
                                  {{3, 0, 2}, {9, 0, 2}},
                                  {{2, 1, 1}, {2, 2, 2}},
                                  {{0, 0, 2}, {4, 3, 3}}};
    if (argc > 1) {
      std::string line = argv[1];
      auto count = 1 + std::count(line.begin(), line.end(), ',');
      available = input::fields(line, count);
      tasks.clear();
      for (int i = 2; i < argc; i++) {
        std::string spec = argv[i];
        auto sep = spec.find(':');
        if (sep == std::string::npos)
          throw std::invalid_argument("Expected allocation:maximum");
        tasks.push_back({input::fields(spec.substr(0, sep), count),
                         input::fields(spec.substr(sep + 1), count)});
      }
    }
    auto state = inspect(available, tasks);
    std::cout << (state.safe() ? "Safe" : "Unsafe") << "  completion order";
    for (auto id : state.order) std::cout << " P" << id;
    if (!state.safe()) {
      std::cout << "  unfinished";
      for (auto id : state.unfinished) std::cout << " P" << id;
    }
    std::cout << '\n';
  } catch (const std::exception& ex) {
    std::cerr << ex.what() << '\n';
    return 2;
  }
}
