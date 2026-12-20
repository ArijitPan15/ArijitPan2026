#include "../median.hpp"

#include <algorithm>
#include <cassert>
#include <climits>
#include <random>

#include "../input.hpp"

int main() {
  RunningMedian extremes;
  assert(extremes.add(INT_MAX) == INT_MAX);
  assert(extremes.add(INT_MAX) == INT_MAX);
  assert(extremes.add(INT_MIN) == INT_MAX);
  assert(extremes.add(INT_MIN) == -0.5);
  RunningMedian tracker;
  std::mt19937 random(17);
  std::vector<int> sorted;
  for (int i = 0; i < 1000; i++) {
    int x = static_cast<int>(random() % 200) - 100;
    sorted.insert(std::lower_bound(sorted.begin(), sorted.end(), x), x);
    assert(tracker.add(x) == (sorted[i / 2] + sorted[(i + 1) / 2]) / 2.0);
  }
  for (const auto* bad : {"9x", "1.5", "", "2147483648"}) {
    try {
      input::number(bad);
      assert(false);
    } catch (const std::invalid_argument&) {
    }
  }
}
