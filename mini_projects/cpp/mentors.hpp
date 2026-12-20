#pragma once
#include <stdexcept>
#include <utility>
#include <vector>

// Each applicant and mentor take at most one match. Preferences are acceptable
// edges, not weights. Augmenting paths can reassign a previous applicant.
class MentorMatcher {
  std::vector<std::vector<int>> accepted;
  std::vector<int> owner, seen;

  bool place(int applicant, int round) {
    for (int mentor : accepted[applicant]) {
      if (seen[mentor] == round) continue;
      seen[mentor] = round;
      if (owner[mentor] == -1 || place(owner[mentor], round)) {
        owner[mentor] = applicant;
        return true;
      }
    }
    return false;
  }

 public:
  std::vector<int> assign(int students, int mentors,
                          const std::vector<std::pair<int, int>>& edges) {
    if (students < 0 || mentors < 0 || students > 1000 || mentors > 1000)
      throw std::invalid_argument("Use 0 to 1000 applicants and mentors");
    accepted.assign(students, {});
    owner.assign(mentors, -1);
    seen.assign(mentors, -1);
    for (auto [s, m] : edges) {
      if (s < 0 || m < 0 || s >= students || m >= mentors)
        throw std::invalid_argument("IDs must be zero-based within each group");
      accepted[s].push_back(m);
    }
    for (int i = 0; i < students; i++) place(i, i);
    std::vector<int> matches(students, -1);
    for (int j = 0; j < mentors; j++)
      if (owner[j] != -1) matches[owner[j]] = j;
    return matches;
  }
};
