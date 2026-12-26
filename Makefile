PYTHON ?= python3
SOLUTIONS := $(wildcard src/[0-9][0-9].py)
DAYS := $(basename $(notdir $(SOLUTIONS)))
INPUT_DAYS := $(basename $(notdir $(wildcard data/*.txt)))

.PHONY: all check $(DAYS)
all: $(filter $(DAYS),$(INPUT_DAYS))

$(DAYS): %: src/%.py data/%.txt
	$(PYTHON) $<

check:
	mypy $(SOLUTIONS)
