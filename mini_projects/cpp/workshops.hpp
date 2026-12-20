#pragma once
#include <algorithm>
#include <stdexcept>
#include <vector>

struct Workshop {
  int start, end, points;
};
struct Selection {
  long long score;
  std::vector<Workshop> sessions;
};

inline Selection choose(std::vector<Workshop> sessions) {
  for (auto s : sessions)
    if (s.start < 0 || s.end <= s.start || s.points < 0)
      throw std::invalid_argument(
          "Use nonnegative times and points, with end after start");
  std::stable_sort(sessions.begin(), sessions.end(),
                   [](auto a, auto b) { return a.end < b.end; });
  const auto n = sessions.size();
  std::vector<long long> best(n + 1, 0);
  std::vector<std::size_t> before(n);
  for (std::size_t i = 0; i < n; i++) {
    // Number of earlier sessions that finish by this start (touching is fine).
    before[i] =
        std::upper_bound(
            sessions.begin(), sessions.begin() + i, sessions[i].start,
            [](int start, Workshop earlier) { return start < earlier.end; }) -
        sessions.begin();
    best[i + 1] = std::max(best[i], sessions[i].points + best[before[i]]);
  }
  Selection result{best[n], {}};
  for (std::size_t i = n; i > 0;) {
    if (best[i] == best[i - 1])
      --i;
    else {
      result.sessions.push_back(sessions[i - 1]);
      i = before[i - 1];
    }
  }
  std::reverse(result.sessions.begin(), result.sessions.end());
  return result;
}
