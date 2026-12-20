#include "../banker.hpp"

#include <cassert>
#include <climits>
#include <numeric>
#include <random>

bool any_order(const std::vector<int>& available,
               const std::vector<Process>& processes) {
  std::vector<int> order(processes.size());
  std::iota(order.begin(), order.end(), 0);
  do {
    auto free = available;
    bool ok = true;
    for (int i : order) {
      for (std::size_t j = 0; j < free.size(); j++) {
        int holding = processes[i].allocated[j];
        if (free[j] + holding < processes[i].maximum[j]) ok = false;
        free[j] += holding;
      }
      if (!ok) break;
    }
    if (ok) return true;
  } while (std::next_permutation(order.begin(), order.end()));
  return false;
}

int main() {
  auto delayed = inspect({1}, {{{1}, {3}}, {{1}, {2}}});
  assert(delayed.safe() && delayed.order == std::vector<std::size_t>({1, 0}));
  assert(!inspect({0, 0}, {{{1, 0}, {1, 1}}, {{0, 1}, {1, 1}}}).safe());
  assert(inspect({INT_MAX}, {{{INT_MAX}, {INT_MAX}}}).available[0] ==
         2LL * INT_MAX);
  try {
    inspect({1}, {{{2}, {1}}});
    assert(false);
  } catch (const std::invalid_argument&) {
  }
  try {
    inspect({1, 1}, {{{1}, {2}}});
    assert(false);
  } catch (const std::invalid_argument&) {
  }
  std::mt19937 rng(22);
  auto draw = [&]() { return static_cast<int>(rng() % 4); };
  for (int run = 0; run < 150; run++) {
    std::vector<Process> tasks;
    for (int i = 0; i < 5; i++) {
      int a = draw(), b = draw();
      tasks.push_back({{a, b}, {a + draw(), b + draw()}});
    }
    std::vector<int> free = {draw(), draw()};
    auto result = inspect(free, tasks);
    assert(result.safe() == any_order(free, tasks));
    assert(result.order.size() + result.unfinished.size() == tasks.size());
  }
}
