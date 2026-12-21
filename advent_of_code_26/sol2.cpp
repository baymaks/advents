#include <iostream>
#include <vector>
#include <fstream>
#include <map>
#include <set>
#include <algorithm>
#include <chrono>
#include <thread>

std::string read_input2()
{
    std::fstream in("inputs/input2.txt");
    std::string line;
    std::getline(in, line);

    return line;
}

int solution2_part1(std::string &program)
{
    std::vector<char> colors{'r', 'o', 'y', 'g', 'b', 'v'};

    int curr_pos = 1;
    for (int i = 0; i < program.length(); i++)
    {
        while (program[i] != colors[curr_pos % 6])
        {
            ++curr_pos;
        }
        ++curr_pos;
    }

    return curr_pos - 1; // compensate for the last loop iteration ++
}

int solution2_part2(std::string &program)
{
    std::vector<char> colors{'r', 'o', 'y', 'g', 'b', 'v'};

    std::map<char, int> counted_colors;
    for (char i : program)
    {
        ++counted_colors[i];
    }

    std::set<char> s{'r'};
    int total_distance = counted_colors['r'] * 6;
    std::string whole_string(counted_colors['r'], 'r');
    int moves = 5;
    int curr_pos = 0;
    while (s.size() != counted_colors.size())
    {
        int idx = (curr_pos + moves) % 6;

        if (moves == -1)
        {
            moves = 5;
        }

        if (counted_colors.count(colors[idx]) && !s.count(colors[idx]))
        {
            total_distance += moves;
            total_distance += (counted_colors[colors[idx]] - 1) * 6;
            whole_string.append(counted_colors[colors[idx]], colors[idx]);
            s.insert(colors[idx]);
            moves = 5;
            curr_pos = idx;
        }
        else
        {
            --moves;
        }
    }

    std::cout << whole_string << "\n";
    return total_distance; // compensate for the last loop iteration ++
}

int main()
{
    std::string example1_part1{"roygbv"};
    std::string example2_part1{"vbgyor"};
    std::string example3_part1{"vvvvvv"};
    std::string example1_part2{"vrvbvg"};
    std::string example2_part2{"groovyyoyo"};
    std::string example3_part2{"roygbvroygbvroygbv"};
    std::string input2 = read_input2();

    std::cout
        << std::to_string(solution2_part1(example1_part1)) << "\n"
        << std::to_string(solution2_part1(example2_part1)) << "\n"
        << std::to_string(solution2_part1(example3_part1)) << "\n"
        << std::to_string(solution2_part2(example1_part2)) << "\n"
        << std::to_string(solution2_part2(example2_part2)) << "\n"
        << std::to_string(solution2_part2(example3_part2)) << "\n"
        << std::to_string(solution2_part2(input2)) << "\n"
        << std::endl;
    return 0;
}