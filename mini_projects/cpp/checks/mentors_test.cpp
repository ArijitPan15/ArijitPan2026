#include "../mentors.hpp"

#include <algorithm>
#include <cassert>
#include <set>

int brute(int mask, int s, int used) {
  if (s == 3) return 0;
  int best = brute(mask, s + 1, used);
  for (int j = 0; j < 3; j++)
    if ((mask & (1 << (3 * s + j))) && !(used & (1 << j)))
      best = std::max(best, 1 + brute(mask, s + 1, used | (1 << j)));
  return best;
}

int main() {
  MentorMatcher matcher;
  assert(matcher.assign(2, 2, {{0, 0}, {0, 1}, {1, 0}}) ==
         std::vector<int>({1, 0}));
  assert(matcher.assign(2, 0, {}) == std::vector<int>({-1, -1}));
  try {
    matcher.assign(2, 2, {{0, 2}});
    assert(false);
  } catch (const std::invalid_argument&) {
  }
  for (int mask = 0; mask < 512; mask++) {
    std::vector<std::pair<int, int>> edges;
    for (int i = 0; i < 9; i++)
      if (mask & (1 << i)) edges.emplace_back(i / 3, i % 3);
    auto result = matcher.assign(3, 3, edges);
    std::set<int> used;
    for (int i = 0; i < 3; i++)
      if (result[i] != -1) {
        assert(mask & (1 << (3 * i + result[i])));
        assert(used.insert(result[i]).second);
      }
    assert(static_cast<int>(used.size()) == brute(mask, 0, 0));
  }
}
