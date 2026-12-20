#pragma once
#include <functional>
#include <queue>
#include <vector>

class RunningMedian {
  std::priority_queue<int> lower;
  std::priority_queue<int, std::vector<int>, std::greater<int>> upper;

 public:
  double add(int value) {
    if (lower.empty() || value <= lower.top())
      lower.push(value);
    else
      upper.push(value);
    // The lower heap has either the same number of elements or one extra.
    if (lower.size() > upper.size() + 1) {
      upper.push(lower.top());
      lower.pop();
    } else if (upper.size() > lower.size()) {
      lower.push(upper.top());
      upper.pop();
    }
    if (lower.size() > upper.size()) return lower.top();
    return (static_cast<long long>(lower.top()) + upper.top()) / 2.0;
  }
};
