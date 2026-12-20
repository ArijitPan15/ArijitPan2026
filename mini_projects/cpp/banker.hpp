#pragma once
#include <algorithm>
#include <stdexcept>
#include <vector>

struct Process {
  std::vector<int> allocated, maximum;
};
struct Safety {
  std::vector<std::size_t> order, unfinished;
  std::vector<long long> available;
  bool safe() const { return unfinished.empty(); }
};

// Safety phase of the banker's algorithm. An unsafe state does not prove a
// deadlock.
inline Safety inspect(const std::vector<int>& free,
                      const std::vector<Process>& tasks) {
  if (free.empty() || free.size() > 64 || tasks.size() > 1000 ||
      std::any_of(free.begin(), free.end(), [](int n) { return n < 0; }))
    throw std::invalid_argument(
        "Use 1 to 64 resource counts and at most 1000 processes");
  for (const auto& p : tasks) {
    if (p.allocated.size() != free.size() || p.maximum.size() != free.size())
      throw std::invalid_argument(
          "Each resource vector must have the same length");
    for (std::size_t i = 0; i < free.size(); i++)
      if (p.allocated[i] < 0 || p.maximum[i] < p.allocated[i])
        throw std::invalid_argument("Expected 0 <= allocated <= maximum");
  }
  Safety result;
  result.available.assign(free.begin(), free.end());
  std::vector<bool> done(tasks.size());
  for (;;) {
    bool progress = false;
    for (std::size_t id = 0; id < tasks.size(); id++) {
      if (done[id]) continue;
      const auto& p = tasks[id];
      bool fits = true;
      for (std::size_t r = 0; r < free.size(); r++)
        if (p.maximum[r] - p.allocated[r] > result.available[r]) fits = false;
      if (!fits) continue;
      for (std::size_t r = 0; r < free.size(); r++)
        result.available[r] += p.allocated[r];
      result.order.push_back(id);
      done[id] = true;
      progress = true;
    }
    if (!progress) break;
  }
  for (std::size_t id = 0; id < tasks.size(); id++)
    if (!done[id]) result.unfinished.push_back(id);
  return result;
}
