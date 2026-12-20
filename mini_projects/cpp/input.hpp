#pragma once
#include <charconv>
#include <stdexcept>
#include <string>
#include <string_view>
#include <vector>

namespace input {
inline int number(std::string_view text) {
  int result = 0;
  auto end = text.data() + text.size();
  auto parsed = std::from_chars(text.data(), end, result);
  if (parsed.ec != std::errc{} || parsed.ptr != end)
    throw std::invalid_argument("Expected a whole number, got " +
                                std::string(text));
  return result;
}

inline std::vector<int> fields(std::string_view text, std::size_t expected) {
  std::vector<int> values;
  for (;;) {
    auto pos = text.find(',');
    values.push_back(number(text.substr(0, pos)));
    if (pos == std::string_view::npos) break;
    text.remove_prefix(pos + 1);
  }
  if (values.size() != expected)
    throw std::invalid_argument("Unexpected number of comma-separated fields");
  return values;
}
}  // namespace input
