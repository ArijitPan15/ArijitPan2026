#pragma once
#include <stdexcept>
#include <vector>

// Fenwick tree. Each node stores the sum over its least significant set bit.
class StudyLog {
  std::vector<long long> tree;
  std::vector<int> minutes;

  void check(int day) const {
    if (day < 1 || day >= static_cast<int>(tree.size()))
      throw std::out_of_range("Day outside the study log");
  }

  long long prefix(int day) const {
    long long total = 0;
    for (; day > 0; day -= day & -day) total += tree[day];
    return total;
  }

 public:
  explicit StudyLog(int days) {
    if (days < 1 || days > 1000000)
      throw std::invalid_argument("Choose 1 to 1000000 days");
    tree.resize(days + 1);
    minutes.resize(days + 1);
  }

  void set(int day, int value) {
    check(day);
    if (value < 0 || value > 1440)
      throw std::invalid_argument("Minutes must be in [0,1440]");
    int difference = value - minutes[day];
    minutes[day] = value;
    for (int i = day; i < static_cast<int>(tree.size()); i += i & -i)
      tree[i] += difference;
  }

  long long total(int first, int last) const {
    check(first);
    check(last);
    if (first > last)
      throw std::invalid_argument("Start day must be at or before end day");
    return prefix(last) - prefix(first - 1);
  }
};
