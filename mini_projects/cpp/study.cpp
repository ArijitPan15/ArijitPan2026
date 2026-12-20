#include "study.hpp"

#include <algorithm>
#include <iostream>

#include "input.hpp"

int main(int argc, char** argv) {
  try {
    StudyLog log(argc > 1 ? input::number(argv[1]) : 7);
    std::vector<std::string> operations(argv + std::min(2, argc), argv + argc);
    if (argc == 1)
      operations = {"set:1,40", "set:3,35", "sum:1,3", "set:1,55", "sum:1,7"};
    for (auto& op : operations) {
      if (op.size() < 5)
        throw std::invalid_argument("Use set:day,minutes or sum:start,end");
      auto v = input::fields(op.substr(4), 2);
      if (op.compare(0, 4, "set:") == 0)
        log.set(v[0], v[1]);
      else if (op.compare(0, 4, "sum:") == 0)
        std::cout << op << "  " << log.total(v[0], v[1]) << " minutes\n";
      else
        throw std::invalid_argument("Unknown operation");
    }
  } catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 2;
  }
}
