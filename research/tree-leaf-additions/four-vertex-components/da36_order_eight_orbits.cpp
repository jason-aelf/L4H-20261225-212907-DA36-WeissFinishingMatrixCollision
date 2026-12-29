// Enumerate labelled simple graph masks modulo all transpositions.
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

constexpr int order = 8;
constexpr int edgeCount = order * (order - 1) / 2;
using Mask = std::uint32_t;

struct Transposition {
  Mask lower;
  Mask upper;
  unsigned shift;
};

int main() {
  std::array<std::array<unsigned, order>, order> index{};
  unsigned nextIndex = 0;
  for (int x = 0; x < order; ++x) {
    for (int y = x + 1; y < order; ++y) {
      index[x][y] = nextIndex;
      index[y][x] = nextIndex++;
    }
  }

  std::array<std::array<Transposition, order - 2>, order - 1> generators{};
  for (int vertex = 0; vertex + 1 < order; ++vertex) {
    unsigned i = 0;
    for (int other = 0; other < order; ++other) {
      if (other == vertex || other == vertex + 1) continue;
      unsigned a = index[vertex][other];
      unsigned b = index[vertex + 1][other];
      if (a > b) std::swap(a, b);
      generators[vertex][i++] = {Mask{1} << a, Mask{1} << b, b - a};
    }
  }

  constexpr Mask limit = Mask{1} << edgeCount;
  std::vector<bool> seen(limit);
  std::vector<Mask> orbit;
  orbit.reserve(40320);
  for (Mask seed = 0; seed < limit; ++seed) {
    if (seen[seed]) continue;
    orbit.clear();
    seen[seed] = true;
    orbit.push_back(seed);
    for (std::size_t i = 0; i < orbit.size(); ++i) {
      Mask mask = orbit[i];
      for (const auto& generator : generators) {
        Mask image = mask;
        for (const auto& [lower, upper, shift] : generator) {
          image = (image & ~(lower | upper)) | ((mask & lower) << shift) |
                  ((mask & upper) >> shift);
        }
        if (!seen[image]) {
          seen[image] = true;
          orbit.push_back(image);
        }
      }
    }

    unsigned reached = 1;
    unsigned previous = 0;
    while (previous != reached) {
      previous = reached;
      for (int x = 0; x < order; ++x) {
        if ((reached & (1U << x)) == 0) continue;
        for (int y = 0; y < order; ++y) {
          if (x == y) continue;
          if (seed & (Mask{1} << index[x][y])) reached |= 1U << y;
        }
      }
    }
    if (reached == (1U << order) - 1) std::cout << seed << '\n';
  }
}
