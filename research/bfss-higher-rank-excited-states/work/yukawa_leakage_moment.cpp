// New exact SU(3) moments needed by the quadratic Yukawa leakage channel.
// Fundamental ribbon pairings evaluate adjoint traces without a Fock matrix.

#include <array>
#include <cassert>
#include <cstdint>
#include <functional>
#include <iostream>
#include <map>
#include <string>
#include <utility>
#include <vector>

using Integer = __int128_t;

std::string decimal(Integer value) {
  if (!value) return "0";
  bool negative = value < 0;
  if (negative) value = -value;
  std::string result;
  while (value) {
    result.insert(result.begin(), char('0' + value % 10));
    value /= 10;
  }
  return negative ? "-" + result : result;
}

Integer gcd(Integer left, Integer right) {
  if (left < 0) left = -left;
  if (right < 0) right = -right;
  while (right) {
    Integer remainder = left % right;
    left = right;
    right = remainder;
  }
  return left;
}

struct Rational {
  Integer numerator;
  Integer denominator;
  Rational(Integer n = 0, Integer d = 1) {
    Integer divisor = gcd(n, d);
    numerator = n / divisor;
    denominator = d / divisor;
  }
  std::string text() const {
    return decimal(numerator) + (denominator == 1 ? "" : "/" + decimal(denominator));
  }
};

Rational operator+(Rational left, Rational right) {
  return {left.numerator * right.denominator + right.numerator * left.denominator,
          left.denominator * right.denominator};
}

Rational operator*(Integer left, Rational right) {
  return {left * right.numerator, right.denominator};
}

struct ComplexInteger {
  std::int64_t real = 0;
  std::int64_t imaginary = 0;
};

const int plane[8] = {0, 3, 12, 15, 48, 51, 60, 63};
int sign_plane[512][8];
int sign_gamma[512][9];

int blade_sign(int left, int right) {
  int count = 0;
  for (int bit = 0; bit < 9; ++bit)
    if (left & (1 << bit)) count += __builtin_popcount(unsigned(right & ((1 << bit) - 1)));
  return count % 2 ? -1 : 1;
}

void prepare_sign() {
  for (int mask = 0; mask < 512; ++mask) {
    for (int j = 0; j < 8; ++j) sign_plane[mask][j] = blade_sign(mask, plane[j]);
    for (int j = 0; j < 9; ++j) sign_gamma[mask][j] = blade_sign(mask, 1 << j);
  }
}

// Returns 16 times the scalar part with each C replaced by its numerator 4C.
ComplexInteger trace_numerator(const std::vector<int> &word, unsigned slots) {
  std::array<ComplexInteger, 8> coefficient{};
  coefficient[0].real = 1;
  int base = 0;
  for (unsigned position = 0; position < word.size(); ++position) {
    if (slots & (1u << position)) {
      std::array<ComplexInteger, 8> next{};
      for (int index = 0; index < 8; ++index) {
        next[index].real += 2 * coefficient[index].real;
        next[index].imaginary += 2 * coefficient[index].imaginary;
        for (int multiplier : {1, 2, 4, 7}) {
          int sign = sign_plane[base ^ plane[index]][multiplier];
          next[index ^ multiplier].real -= sign * coefficient[index].imaginary;
          next[index ^ multiplier].imaginary += sign * coefficient[index].real;
        }
      }
      coefficient = next;
    }
    for (int index = 0; index < 8; ++index) {
      int sign = sign_gamma[base ^ plane[index]][word[position]];
      coefficient[index].real *= sign;
      coefficient[index].imaginary *= sign;
    }
    base ^= 1 << word[position];
  }
  for (int index = 0; index < 8; ++index) {
    if (base == plane[index])
      return {16 * coefficient[index].real, 16 * coefficient[index].imaginary};
  }
  return {};
}

struct SpinTerm {
  int twice_coefficient;
  unsigned slots;
};

const std::vector<SpinTerm> fourth = {
  {1, 1}, {-4, 3}, {-3, 5}, {12, 7}, {-6, 15}
};

const std::vector<SpinTerm> sixth = {
  {1, 1}, {-6, 3}, {-15, 5}, {-10, 9},
  {30, 7}, {60, 11}, {60, 19}, {30, 21},
  {-120, 15}, {-180, 23}, {-90, 27}, {360, 31}, {-120, 63}
};

ComplexInteger spin_numerator(const std::vector<int> &word) {
  const auto &terms = word.size() == 4 ? fourth : sixth;
  ComplexInteger result;
  for (auto term : terms) {
    auto trace = trace_numerator(word, term.slots);
    int count = __builtin_popcount(term.slots);
    std::int64_t scale = term.twice_coefficient * (std::int64_t(1) << (2 * (word.size() - count)));
    result.real += scale * trace.real;
    result.imaginary += scale * trace.imaginary;
  }
  return result;
}

int partition_code(const std::vector<int> &partition) {
  int result = 0, place = 1;
  for (int value : partition) {
    result += place * value;
    place *= 4;
  }
  return result;
}

std::int64_t spin_sum(const std::vector<int> &partition) {
  int count = 0;
  for (int value : partition) if (value + 1 > count) count = value + 1;
  std::vector<int> assignment(count), word(partition.size());
  ComplexInteger result;
  std::function<void(int)> visit = [&](int level) {
    if (level == count) {
      for (unsigned j = 0; j < word.size(); ++j) word[j] = assignment[partition[j]];
      auto value = spin_numerator(word);
      result.real += value.real;
      result.imaginary += value.imaginary;
      return;
    }
    for (int value = 0; value < 9; ++value) {
      assignment[level] = value;
      visit(level + 1);
    }
  };
  visit(0);
  assert(result.imaginary == 0);
  return result.real;
}

std::array<std::int64_t, 256> spin_fourth_table() {
  std::array<std::int64_t, 256> result{};
  std::vector<int> partition(4);
  std::function<void(int, int)> visit = [&](int position, int maximum) {
    if (position == 4) {
      result[partition_code(partition)] = spin_sum(partition);
      return;
    }
    for (int value = 0; value <= maximum + 1; ++value) {
      partition[position] = value;
      visit(position + 1, value > maximum ? value : maximum);
    }
  };
  visit(1, 0);
  return result;
}

struct Boundary {
  std::array<int, 16> next{};
  int sign = 1;
  int additional_color_power = 0;
};

void add_cycle(Boundary &boundary, const std::vector<int> &cycle) {
  for (unsigned j = 0; j < cycle.size(); ++j)
    boundary.next[cycle[j]] = cycle[(j + 1) % cycle.size()];
}

void add_potential(Boundary &boundary, int first, int vertices, int mask) {
  for (int j = 0; j < vertices; ++j) {
    int start = first + 4 * j;
    if (mask & (1 << j)) {
      add_cycle(boundary, {start, start + 2, start + 1, start + 3});
      boundary.sign *= -1;
    } else {
      add_cycle(boundary, {start, start + 1, start + 2, start + 3});
    }
  }
}

std::vector<Boundary> adjoint_boundary(int length, int potentials) {
  std::vector<Boundary> result;
  for (int subset = 0; subset < (1 << length); ++subset) {
    Boundary initial;
    std::vector<int> left, right;
    for (int j = 0; j < length; ++j) {
      if (subset & (1 << j)) left.push_back(j);
      else right.insert(right.begin(), j);
    }
    if (left.empty()) ++initial.additional_color_power;
    else add_cycle(initial, left);
    if (right.empty()) ++initial.additional_color_power;
    else add_cycle(initial, right);
    if ((length - __builtin_popcount(unsigned(subset))) % 2) initial.sign = -1;
    for (int mask = 0; mask < (1 << potentials); ++mask) {
      auto boundary = initial;
      add_potential(boundary, length, potentials, mask);
      result.push_back(boundary);
    }
  }
  return result;
}

std::vector<Boundary> radius_square_boundary(int potentials) {
  std::vector<Boundary> result;
  for (int split = 0; split < 4; ++split) {
    Boundary initial;
    initial.additional_color_power = 2 - __builtin_popcount(unsigned(split));
    initial.sign = __builtin_popcount(unsigned(split)) % 2 ? -1 : 1;
    for (int j = 0; j < 2; ++j) {
      if (split & (1 << j)) {
        add_cycle(initial, {2 * j});
        add_cycle(initial, {2 * j + 1});
      } else add_cycle(initial, {2 * j, 2 * j + 1});
    }
    for (int mask = 0; mask < (1 << potentials); ++mask) {
      auto boundary = initial;
      add_potential(boundary, 4, potentials, mask);
      result.push_back(boundary);
    }
  }
  return result;
}

Integer color_sum(const std::array<int, 16> &partner, int length,
                  const std::vector<Boundary> &boundaries) {
  static std::array<Integer, 20> power = [] {
    std::array<Integer, 20> result{};
    result[0] = 1;
    for (unsigned j = 1; j < result.size(); ++j) result[j] = 3 * result[j - 1];
    return result;
  }();
  Integer result = 0;
  for (const auto &boundary : boundaries) {
    int cycles = boundary.additional_color_power;
    unsigned visited = 0;
    for (int j = 0; j < length; ++j) {
      if (!(visited & (1u << j))) {
        ++cycles;
        int next = j;
        do {
          visited |= 1u << next;
          next = boundary.next[partner[next]];
        } while (!(visited & (1u << next)));
      }
    }
    result += boundary.sign * power[cycles];
  }
  return result;
}

void pairings(int length, const std::function<void(const std::array<int, 16> &)> &evaluate) {
  std::array<int, 16> partner;
  partner.fill(-1);
  std::function<void(int)> visit = [&](int first) {
    while (first < length && partner[first] >= 0) ++first;
    if (first == length) {
      evaluate(partner);
      return;
    }
    for (int next = first + 1; next < length; ++next) {
      if (partner[next] < 0) {
        partner[first] = next;
        partner[next] = first;
        visit(first + 1);
        partner[first] = partner[next] = -1;
      }
    }
  };
  visit(0);
}

struct SpatialPartition {
  std::array<int, 8> root{};
  int components;
  SpatialPartition(const std::array<int, 16> &partner, int potentials, bool adjoint) {
    int count = (adjoint ? 4 : 2) + 2 * potentials;
    for (int j = 0; j < count; ++j) root[j] = j;
    auto label = [&](int j) {
      if (j < 4) return adjoint ? j : j / 2;
      return (adjoint ? 4 : 2) + (j - 4) / 2;
    };
    auto find = [&](int j) {
      while (root[j] != j) j = root[j];
      return j;
    };
    components = count;
    for (int j = 0; j < 4 + 4 * potentials; ++j) {
      if (j < partner[j]) {
        int left = find(label(j)), right = find(label(partner[j]));
        if (left != right) {
          root[left] = right;
          --components;
        }
      }
    }
    for (int j = 0; j < count; ++j) root[j] = find(j);
  }
};

Integer integer_power(int base, int exponent) {
  Integer result = 1;
  for (int j = 0; j < exponent; ++j) result *= base;
  return result;
}

Rational mixed_fourth(int potentials, const std::array<std::int64_t, 256> &spin) {
  auto adjoint = adjoint_boundary(4, potentials);
  auto radius = radius_square_boundary(potentials);
  Integer cumulant_numerator = 0, gaussian_numerator = 0;
  pairings(4 + 4 * potentials, [&](const auto &partner) {
    SpatialPartition partition(partner, potentials, true);
    std::map<int, int> distinct;
    std::vector<int> pattern;
    for (int j = 0; j < 4; ++j) {
      int root = partition.root[j];
      if (!distinct.count(root)) distinct[root] = int(distinct.size());
      pattern.push_back(distinct[root]);
    }
    cumulant_numerator +=
      color_sum(partner, 4 + 4 * potentials, adjoint)
      * spin[partition_code(pattern)]
      * integer_power(9, partition.components - int(distinct.size()));
    SpatialPartition active(partner, potentials, false);
    int active_count = active.root[0] == active.root[1] ? 1 : 2;
    gaussian_numerator +=
      color_sum(partner, 4 + 4 * potentials, radius)
      * integer_power(6, active_count) * integer_power(9, active.components - active_count);
  });
  Integer covariance_denominator = Integer(1) << (2 + 3 * potentials);
  return Rational(cumulant_numerator, 512 * covariance_denominator)
       + Rational(48 * gaussian_numerator, covariance_denominator);
}

Rational mixed_cumulant() {
  // E[kappa2 kappa4] from the active/passive variance polynomial.
  Integer aa = 0, ap = 0, pp = 0;
  for (int i = 0; i < 9; ++i) {
    for (int j = 0; j < 9; ++j) {
      Integer value =
        4 * spin_numerator({i, i, j, j}).real
        + 2 * spin_numerator({i, j, i, j}).real
        + 4 * spin_numerator({i, j, j, i}).real;
      if (i < 6 && j < 6) aa += value;
      else if (i >= 6 && j >= 6) pp += value;
      else ap += value;
    }
  }
  std::cout << "\"fourth_anisotropic_spin_numerator\":{\"aa\":\"" << decimal(aa)
            << "\",\"ap\":\"" << decimal(ap) << "\",\"pp\":\"" << decimal(pp) << "\"},\n";
  return {12 * 72 * (26 * aa + 25 * ap + 24 * pp), 2048};
}

Rational sixth_cumulant() {
  auto boundaries = adjoint_boundary(6, 0);
  Integer numerator = 0;
  pairings(6, [&](const auto &partner) {
    std::vector<int> pattern(6, -1);
    int next = 0;
    for (int j = 0; j < 6; ++j) {
      if (pattern[j] < 0) {
        pattern[j] = pattern[partner[j]] = next;
        ++next;
      }
    }
    numerator += color_sum(partner, 6, boundaries) * spin_sum(pattern);
  });
  return {numerator, 8192 * 8};
}

int main() {
  prepare_sign();
  auto spin = spin_fourth_table();
  std::cout << "{\n";
  auto mixed = mixed_cumulant();
  auto sixth_value = sixth_cumulant();
  // kappa1=kappa3=0 for the extremal seed; the active radius has gamma shape 24.
  Rational sixth_moment = Rational(404352000) + 15 * mixed + sixth_value;
  std::cout << "\"mixed_second_fourth_cumulant\":\"" << mixed.text() << "\",\n"
            << "\"sixth_cumulant\":\"" << sixth_value.text() << "\",\n"
            << "\"B6\":\"" << sixth_moment.text() << "\",\n"
            << "\"V_B4\":\"" << mixed_fourth(1, spin).text() << "\",\n"
            << "\"V2_B4\":\"" << mixed_fourth(2, spin).text() << "\"\n}\n";
  return 0;
}
