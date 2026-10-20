// Exact Gaussian moments of the specified BFSS quartic potential.
// The full U(N) Gaussian gives the same commutator polynomial as SU(N).
// This enumerates only Wick pairings (at most 15!! for the fourth moment),
// not a coordinate grid or the fermion Fock space.

#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

using Integer = __int128_t;

std::string decimal(Integer value) {
  if (value == 0) return "0";
  bool negative = value < 0;
  if (negative) value = -value;
  std::string text;
  while (value != 0) {
    text.insert(text.begin(), char('0' + value % 10));
    value /= 10;
  }
  return negative ? "-" + text : text;
}

struct Moment {
  int order;
  int count;
  int rank;
  int dimension;
  std::array<int, 16> partner{};
  std::vector<std::array<int, 16>> boundary;
  std::vector<int> sign;
  std::array<Integer, 17> color_power{};
  std::array<Integer, 9> spatial_power{};
  Integer total = 0;
  std::uint64_t pairings = 0;

  Moment(int m, int n, int d) : order(m), count(4 * m), rank(n), dimension(d) {
    partner.fill(-1);
    color_power[0] = spatial_power[0] = 1;
    for (int j = 1; j <= 16; ++j) color_power[j] = color_power[j - 1] * rank;
    for (int j = 1; j <= 8; ++j) spatial_power[j] = spatial_power[j - 1] * dimension;
    for (int mask = 0; mask < (1 << order); ++mask) {
      std::array<int, 16> permutation{};
      for (int j = 0; j < count; ++j) permutation[j] = j;
      for (int vertex = 0; vertex < order; ++vertex) {
        if (mask & (1 << vertex)) {
          std::swap(permutation[4 * vertex + 1], permutation[4 * vertex + 2]);
        }
      }
      std::array<int, 16> gamma{};
      for (int j = 0; j < count; ++j) {
        int moved = permutation[j];
        int successor = 4 * (moved / 4) + (moved + 1) % 4;
        gamma[j] = permutation[successor];
      }
      boundary.push_back(gamma);
      sign.push_back(__builtin_popcount(static_cast<unsigned>(mask)) % 2 ? -1 : 1);
    }
  }

  void evaluate() {
    int representative[8];
    for (int j = 0; j < 2 * order; ++j) representative[j] = j;
    auto find = [&](int j) {
      while (representative[j] != j) j = representative[j];
      return j;
    };
    int spatial_components = 2 * order;
    for (int j = 0; j < count; ++j) {
      if (j < partner[j]) {
        int left = find(j / 2), right = find(partner[j] / 2);
        if (left != right) {
          representative[left] = right;
          --spatial_components;
        }
      }
    }
    Integer color_sum = 0;
    for (std::size_t term = 0; term < boundary.size(); ++term) {
      unsigned visited = 0;
      int cycles = 0;
      const auto &gamma = boundary[term];
      for (int j = 0; j < count; ++j) {
        if (!(visited & (1u << j))) {
          ++cycles;
          int next = j;
          do {
            visited |= 1u << next;
            next = gamma[partner[next]];
          } while (!(visited & (1u << next)));
        }
      }
      color_sum += sign[term] * color_power[cycles];
    }
    total += color_sum * spatial_power[spatial_components];
    ++pairings;
  }

  void enumerate(int first = 0) {
    while (first < count && partner[first] != -1) ++first;
    if (first == count) {
      evaluate();
      return;
    }
    for (int next = first + 1; next < count; ++next) {
      if (partner[next] == -1) {
        partner[first] = next;
        partner[next] = first;
        enumerate(first + 1);
        partner[first] = partner[next] = -1;
      }
    }
  }
};

int main(int argc, char **argv) {
  int order = argc > 1 ? std::atoi(argv[1]) : 4;
  if (order < 1 || order > 4) return 2;
  Moment moment(order, 3, 9);
  moment.enumerate();
  // Each vertex contributes 1/2. At omega=1, each Wick edge contributes 1/2.
  Integer denominator = Integer(1) << (3 * order);
  Integer left = moment.total, right = denominator;
  while (right != 0) {
    Integer remainder = left % right;
    left = right;
    right = remainder;
  }
  Integer numerator_reduced = moment.total / left;
  Integer denominator_reduced = denominator / left;
  std::cout << "{\"order\":" << order << ",\"rank\":3,\"spatial_dimension\":9,"
            << "\"pairing_count\":" << moment.pairings
            << ",\"signed_sum\":\"" << decimal(moment.total) << "\","
            << "\"denominator\":\"" << decimal(denominator) << "\","
            << "\"moment_at_width_one\":\"" << decimal(numerator_reduced)
            << (denominator_reduced == 1 ? "" : "/" + decimal(denominator_reduced)) << "\"}\n";
  return 0;
}
