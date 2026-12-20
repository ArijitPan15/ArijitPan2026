#include "shuttle.hpp"

#include <iostream>

#include "input.hpp"

int main(int argc, char** argv) {
  int stops = 5, start = 0, end = 4;
  std::vector<Link> links = {
      {0, 1, 1}, {0, 2, 0}, {2, 1, 0}, {1, 3, 1}, {3, 4, 0}};
  try {
    if (argc > 1) {
      if (argc < 4)
        throw std::invalid_argument(
            "Use stops start end followed by from,to,cost links");
      stops = input::number(argv[1]);
      start = input::number(argv[2]);
      end = input::number(argv[3]);
      links.clear();
      for (int i = 4; i < argc; i++) {
        auto v = input::fields(argv[i], 3);
        links.push_back({v[0], v[1], v[2]});
      }
    }
    auto result = cheapest(stops, start, end, links);
    if (result.fare < 0)
      std::cout << "Unreachable\n";
    else {
      std::cout << "Fare " << result.fare << "  route";
      for (int stop : result.stops) std::cout << " " << stop;
      std::cout << '\n';
    }
  } catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 2;
  }
}
