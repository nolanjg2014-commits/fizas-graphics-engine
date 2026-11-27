import time

# ANSI color codes
COLORS = {
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "magenta": "\033[95m",
    "cyan": "\033[96m",
    "white": "\033[97m",
    "orange": "\033[38;5;208m",  # Updated to 256-color ANSI sequence for true orange
    "reset": "\033[0m"
}

RAINBOW_SEQUENCE = [COLORS["red"], COLORS["orange"], COLORS["yellow"], COLORS["green"], COLORS["cyan"], COLORS["blue"], COLORS["magenta"]]

def print_rainbow(lines):
  """Prints a list of strings with each line colored sequentially in a rainbow cycle."""
  for i, line in enumerate(lines):
    color = RAINBOW_SEQUENCE[i % len(RAINBOW_SEQUENCE)]
    print(f"{color}{line}{COLORS['reset']}")

print("booting up graphics engine...")
time.sleep(2)
print("loading...")
time.sleep(1)
print("welcome to fizas graphics engine\n")

while True:
  choice = input("what do you want to make (type 'exit' to quit): ").strip().lower()

  if choice == "exit" or choice == "quit":
    print("shutting down graphics engine... goodbye!")
    break

  # Check if the shape is valid before asking for color
  valid_shapes = [
      "square", "triangle", "circle", "rectangle", "rhombus", "rombis", "diamond", "dimond", "hexagon",
      "cat", "dog", "bunny", "rabbit", "mouse", "owl", "fish", 
      "snake", "bird", "penguin", "bear", "elephant", "giraffe"
  ]

  if choice not in valid_shapes:
    print("still being coded")
    print()
    print("Copyright © 2026 nolan garland")
    continue

  # Ask the user for a color choice
  color_choice = input("what color? (red, green, blue, yellow, magenta, cyan, white, orange, rainbow): ").strip().lower()
  is_rainbow = (color_choice == "rainbow")
  color_code = COLORS.get(color_choice, COLORS["reset"])

  # Store the lines of ASCII art for the selected shape
  lines = []

  if choice == "square":
    lines = [
      "┌─────────┐",
      "│         │",
      "│         │",
      "│         │",
      "└─────────┘"
    ]
  elif choice == "triangle":
    lines = [
      "     /\\",
      "    /  \\",
      "   /    \\",
      "  /      \\",
      " /________\\"
    ]
  elif choice == "circle":
    lines = [
      "    .----.",
      "  /        \\",
      " |          |",
      "  \\        /",
      "    '----'"
    ]
  elif choice == "rectangle":
    lines = [
      "┌───────────────┐",
      "│               │",
      "│               │",
      "└───────────────┘"
    ]
  elif choice in ["rhombus", "rombis", "diamond", "dimond"]:
    lines = [
      "     /\\",
      "    /  \\",
      "   /    \\",
      "  /      \\",
      "  \\      /",
      "   \\    /",
      "    \\  /",
      "     \\/"
    ]
  elif choice == "hexagon":
    lines = [
      "    ______ ",
      "   /      \\",
      "  /        \\",
      "  \\        /",
      "   \\______/"
    ]
  elif choice == "cat":
    lines = [
      " /\\_/\\ ",
      "( o.o )",
      " > ^ < "
    ]
  elif choice == "dog":
    lines = [
      " /\\__ /\\ ",
      "(_/o o\\_)",
      "  \\ = /  ",
      "   _\"_   "
    ]
  elif choice in ["bunny", "rabbit"]:
    lines = [
      " (\\_/) ",
      " (o.o) ",
      '(")(")'
    ]
  elif choice == "mouse":
    lines = [
      " _  _ ",
      "(o)(o)--. ",
      " \\_   / ",
      "   =__= "
    ]
  elif choice == "owl":
    lines = [
      " {~._.~} ",
      "  ( Y )  ",
      " (:_\"_:) ",
      " (\"_\") "
    ]
  elif choice == "fish":
    lines = [
      " |\\    ___ ",
      " | \\_ / o \\",
      " <___)(_  _/",
      " | /  \\___/",
      " |/         "
    ]
  elif choice == "snake":
    lines = [
      "      __    ",
      "   _ /  \\_ ",
      "  / \\_ _//\\",
      "  \\__/\\_\\//",
      "       \\_/ "
    ]
  elif choice == "bird":
    lines = [
      "   __   ",
      "  (o_>  ",
      "  //\\  ",
      "  V_/_  "
    ]
  elif choice == "penguin":
    lines = [
      "  (o_o) ",
      "  /( )\\",
      "  _/_\\_"
    ]
  elif choice == "bear":
    lines = [
      " (\\_/) ",
      " (-.-) ",
      "(\")_(\")"
    ]
  elif choice == "elephant":
    lines = [
      "  /\\_/\\  ",
      " / o o \\ ",
      "(   _   )",
      " \\_/ \\_/"
    ]
  elif choice == "giraffe":
    lines = [
      "  (\\_/)  ",
      "  (o o)  ",
      "   | |   ",
      "   | |   ",
      "  /   \\ "
    ]

  # Draw the shape with either sequential rainbow colors or solid color
  if is_rainbow:
    print_rainbow(lines)
  else:
    print(color_code, end="")
    for line in lines:
      print(line)
    print(COLORS["reset"], end="")

  print()  # Add an empty line for readability between loops
  # Copyright © 2026 nolan garland
  print("Copyright © 2026 nolan garland")