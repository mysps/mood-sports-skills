import argparse

parser = argparse.ArgumentParser(description="Score answered MOOD recovery questions.")
parser.add_argument("answers", nargs="+", type=int, choices=range(1, 6))
answers = parser.parse_args().answers
if len(answers) > 5:
    parser.error("Provide at most five answers.")
percent = round(100 * sum(answers) / (5 * len(answers)))
bands = [(80, "Go Hard"), (60, "Train Smart"), (45, "Go Easy"),
         (30, "Rest or Recover"), (0, "Full Rest Day")]
label = next(label for minimum, label in bands if percent >= minimum)
print(f"{len(answers)}/5 answered, {percent}% — {label}")
