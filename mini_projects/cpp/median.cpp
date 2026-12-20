#include "median.hpp"

#include <iomanip>
#include <iostream>

#include "input.hpp"

int main(int argc, char** argv) {
  try {
    std::vector<int> readings;
    for (int i = 1; i < argc; i++) readings.push_back(input::number(argv[i]));
    if (readings.empty()) readings = {32, 18, 91, 25, 8, 42};
    RunningMedian window;
    std::cout << std::fixed << std::setprecision(1);
    for (int sample : readings)
      std::cout << sample << "  median " << window.add(sample) << '\n';
  } catch (const std::exception& ex) {
    std::cerr << ex.what() << '\n';
    return 2;
  }
}
