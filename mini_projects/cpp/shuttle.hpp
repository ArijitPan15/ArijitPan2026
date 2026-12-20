#pragma once
#include <algorithm>
#include <deque>
#include <limits>
#include <stdexcept>
#include <utility>
#include <vector>

struct Link {
  int from, to, cost;
};
struct Itinerary {
  int fare;
  std::vector<int> stops;
};

inline Itinerary cheapest(int count, int origin, int target,
                          const std::vector<Link>& links) {
  if (count < 1 || count > 100000)
    throw std::invalid_argument("Use 1 to 100000 stops");
  auto valid = [count](int id) { return id >= 0 && id < count; };
  if (!valid(origin) || !valid(target))
    throw std::invalid_argument("Stop outside network");
  std::vector<std::vector<std::pair<int, int>>> graph(count);
  for (auto [from, to, cost] : links) {
    if (!valid(from) || !valid(to) || (cost != 0 && cost != 1))
      throw std::invalid_argument(
          "Use directed links from,to,cost with cost 0 or 1");
    graph[from].emplace_back(to, cost);
  }
  // A free link stays at the current distance. A paid link joins the next
  // layer.
  std::deque<int> queue{origin};
  std::vector<int> fare(count, std::numeric_limits<int>::max()),
      parent(count, -1);
  std::vector<bool> done(count);
  fare[origin] = 0;
  while (!queue.empty()) {
    int node = queue.front();
    queue.pop_front();
    if (done[node]) continue;
    done[node] = true;
    if (node == target) break;
    for (auto [next, price] : graph[node]) {
      if (fare[node] + price >= fare[next]) continue;
      fare[next] = fare[node] + price;
      parent[next] = node;
      if (price)
        queue.push_back(next);
      else
        queue.push_front(next);
    }
  }
  if (!done[target]) return {-1, {}};
  std::vector<int> path;
  for (int at = target; at != -1; at = parent[at]) path.push_back(at);
  std::reverse(path.begin(), path.end());
  return {fare[target], path};
}
