#include "../study.hpp"

#include <algorithm>
#include <cassert>
#include <numeric>
#include <random>

int main() {
  StudyLog log(30);
  std::vector<int> plain(30);
  std::mt19937 rng(87);
  for (int step = 0; step < 2000; step++) {
    int day = rng() % 30, minutes = rng() % 1441;
    log.set(day + 1, minutes);
    plain[day] = minutes;
    int first = rng() % 30, last = rng() % 30;
    if (first > last) std::swap(first, last);
    assert(
        log.total(first + 1, last + 1) ==
        std::accumulate(plain.begin() + first, plain.begin() + last + 1, 0LL));
  }
  for (int day : {0, 31}) {
    try {
      log.set(day, 1);
      assert(false);
    } catch (const std::out_of_range&) {
    }
  }
  try {
    log.total(2, 1);
    assert(false);
  } catch (const std::invalid_argument&) {
  }
  try {
    log.set(1, 1441);
    assert(false);
  } catch (const std::invalid_argument&) {
  }
}
