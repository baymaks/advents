#include <iostream>
#include <vector>
#include <map>
#include <algorithm>
#include <fstream>

std::vector<int> read_input1()
{
    std::ifstream in("inputs/input1.txt");
    if (!in)
    {
        std::cerr << "could not open the file!\n";
        exit;
    }

    std::vector<int> numbers;
    int x;
    while (in >> x)
    {
        numbers.push_back(x);
    }

    std::cerr << "# of lines in file: " << numbers.size() << "\n";
    return numbers;
}

std::pair<int, int> solution1(std::vector<int> &numbers)
{
    std::map<int, int> id_count;
    for (int i : numbers)
    {
        ++id_count[i];
    }

    std::vector<std::pair<int, int>> vec(id_count.begin(), id_count.end());

    std::sort(vec.begin(), vec.end(), [](const auto &a, const auto &b)
              { return a.second >= b.second; });

    int size = vec.size();

    return std::pair<int, int>(
        vec[0].first * vec[1].first * vec[2].first,
        vec[size - 3].first * vec[size - 2].first * vec[size - 1].first);
}

int main()
{
    std::vector<int> practice = {
        57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43,
        76, 43, 78, 57, 45, 57, 76, 43, 43, 76};
    std::vector<int> numbers = read_input1();

    std::pair<int, int> solution = solution1(numbers);

    std::cout << "part 1: "
              << solution.first
              << "\n"
              << "part 2: "
              << solution.second << std::endl;
    return 0;
}