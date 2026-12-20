#include "../workshops.hpp"

#include <cassert>
#include <climits>
#include <random>

// Enumerate every compatible subset in start order, independent of the DP
// table.
long long brute(const std::vector<Workshop>& items, std::size_t i, int free) {
  if (i == items.size()) return 0;
  long long best = brute(items, i + 1, free);
  if (items[i].start >= free)
    best = std::max(best, items[i].points + brute(items, i + 1, items[i].end));
  return best;
}

int main() {
  assert(choose({}).score == 0);
  assert(choose({{1, 2, INT_MAX}, {2, 3, INT_MAX}}).score == 2LL * INT_MAX);
  assert(choose({{0, 5, 7}, {1, 3, 3}, {3, 5, 5}}).score == 8);
  try {
    choose({{2, 1, 4}});
    assert(false);
  } catch (const std::invalid_argument&) {
  }
  std::mt19937 rng(99);
  for (int run = 0; run < 200; run++) {
    std::vector<Workshop> data;
    for (int j = 0; j < 12; j++) {
      int start = rng() % 18;
      data.push_back({start, start + 1 + static_cast<int>(rng() % 5),
                      static_cast<int>(rng() % 21)});
    }
    auto plan = choose(data);
    std::sort(data.begin(), data.end(),
              [](auto x, auto y) { return x.start < y.start; });
    assert(plan.score == brute(data, 0, 0));
    int end = 0, total = 0;
    for (auto s : plan.sessions) {
      assert(s.start >= end);
      total += s.points;
      end = s.end;
    }
    assert(total == plan.score);
  }
}
