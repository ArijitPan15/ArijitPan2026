#include "../shuttle.hpp"

#include <cassert>
#include <random>

int main() {
  assert(cheapest(1, 0, 0, {}).fare == 0);
  assert(cheapest(2, 0, 1, {{1, 0, 0}}).fare == -1);
  assert(
      cheapest(3, 0, 2, {{0, 2, 1}, {0, 1, 0}, {1, 2, 0}, {2, 0, 0}}).stops ==
      std::vector<int>({0, 1, 2}));
  try {
    cheapest(2, 0, 1, {{0, 1, 2}});
    assert(false);
  } catch (const std::invalid_argument&) {
  }
  std::mt19937 rng(30);
  for (int run = 0; run < 80; run++) {
    constexpr int n = 7;
    std::vector<Link> links;
    int dist[n][n];
    for (int i = 0; i < n; i++)
      for (int j = 0; j < n; j++) {
        dist[i][j] = i == j ? 0 : 999;
        if (i != j && rng() % 4 == 0) {
          dist[i][j] = rng() % 2;
          links.push_back({i, j, dist[i][j]});
        }
      }
    for (int k = 0; k < n; k++)
      for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
          dist[i][j] = std::min(dist[i][j], dist[i][k] + dist[k][j]);
    for (int i = 0; i < n; i++)
      for (int j = 0; j < n; j++) {
        auto result = cheapest(n, i, j, links);
        assert(result.fare == (dist[i][j] == 999 ? -1 : dist[i][j]));
        if (result.fare >= 0) {
          assert(result.stops.front() == i && result.stops.back() == j);
          int cost = 0;
          for (std::size_t p = 1; p < result.stops.size(); p++) {
            auto link = std::find_if(links.begin(), links.end(), [&](Link l) {
              return l.from == result.stops[p - 1] && l.to == result.stops[p];
            });
            assert(link != links.end());
            cost += link->cost;
          }
          assert(cost == result.fare);
        }
      }
  }
}
