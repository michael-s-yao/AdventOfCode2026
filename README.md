# [Advent of Code 2026](https://adventofcode.com/2026): Python Solutions

[![LICENSE](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![CONTACT](https://img.shields.io/badge/contact-michael.yao%40pennmedicine.upenn.edu-blue)](mailto:michael.yao@pennmedicine.upenn.edu)

## Usage

Clone the repository and create a directory for your puzzle inputs.

```bash
git clone https://github.com/michael-s-yao/AdventOfCode2026
cd AdventOfCode2026
mkdir -p data
```

Next, download your puzzle inputs into the new data subdirectory in this repository. The puzzle input for day `[DAY_NUM]` should be in `data/[DAY_NUM].txt`. You can then run

```bash
docker build -t aoc2026 . && docker run --rm aoc2026 make all
```

If you'd only like to solve the puzzle for day `[DAY_NUM]`, you can run

```bash
docker build -t aoc2026 . && docker run --rm aoc2026 make [DAY_NUM]
```

Happy holidays! &#x1F384;

## License

This repository is MIT licensed (see [LICENSE](LICENSE)).
