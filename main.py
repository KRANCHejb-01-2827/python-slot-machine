import random

# --- GAME CONSTANTS ---
MAX_LINES = 3          # Maximum number of lines a user can bet on
MAX_BET = 100          # Maximum allowed bet per line
MIN_BET = 1            # Minimum allowed bet per line

ROWS = 3               # Number of rows in the slot machine
COLS = 3               # Number of columns in the slot machine

# Symbol frequency: determines how often each symbol appears in the slot machine
symbol_count = {
    "A": 2,  # Rare symbol, appears 2 times
    "B": 4,  # Appears 4 times
    "C": 6,  # Appears 6 times
    "D": 8   # Common symbol, appears 8 times
}

# Symbol values: multiplier for winnings
symbol_value = {
    "A": 5,  # Highest value
    "B": 4,
    "C": 3,
    "D": 2   # Lowest value
}

# --- FUNCTION DEFINITIONS ---

def check_winnings(columns, lines, bet, values):
    """
    Check if the player has winning lines in their slot machine spin.
    For each line, if all symbols match across columns, the player wins.
    Returns total winnings and list of winning lines.
    """
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]   # First symbol in the line
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:  # If any symbol doesn’t match, break
                break
        else:
            # If loop completes with no break, line is a winning line
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)
    return winnings, winning_lines


def get_slot_machine_spin(rows, cols, symbols):
    """
    Generate a random spin for the slot machine.
    Each column is filled with symbols based on their frequency.
    """
    all_symbols = []
    for symbol, symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)
    
    columns = []
    for col in range(cols):
        column = []
        current_symbols = all_symbols[:]  # Copy list so each column is independent
        for row in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)  # Prevent symbol repetition within column
            column.append(value)
        columns.append(column)
    return columns


def print_slot_machine(columns):
    """
    Print the slot machine in a grid format.
    Example:
    A | B | C
    D | C | A
    """
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" | ")
            else:
                print(column[row], end="")
        print()   


def deposit():
    """
    Ask the player how much money they want to deposit.
    Must be a positive integer.
    """
    while True:
        amount = input("What would you like to deposit? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater than 0.")
        else:
            print("Please enter a valid number.")
    return amount        


def get_number_of_lines():
    """
    Ask the player how many lines they want to bet on.
    Must be between 1 and MAX_LINES.
    """
    while True:
        lines = input("Enter the number of lines to bet on (1-" + str(MAX_LINES) + ")? ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                break
            else:
                print("Enter a valid number of lines.")
        else:
            print("Please enter a number.")
    return lines 


def get_bet():
    """
    Ask the player how much they want to bet per line.
    Must be between MIN_BET and MAX_BET.
    """
    while True: 
        amount = input("What would you like to bet on each line? $")
        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                break
            else:
                print(f"Amount must be between ${MIN_BET} - ${MAX_BET}.")
        else:
            print("Please enter a valid number.")
    return amount 


def spin(balance):
    """
    Handle one round of spinning:
    - Ask for number of lines and bet amount
    - Check if the user has enough balance
    - Spin the slot machine and display results
    - Return net winnings (winnings - total_bet)
    """
    lines = get_number_of_lines()
    while True:
        bet = get_bet()
        total_bet = bet * lines
        if total_bet > balance:
            print(f"You do not have enough to bet that amount, your current balance is: ${balance}")
        else:
            break

    print(f"You are betting ${bet} on {lines} lines. Total bet is equal to: ${total_bet}")

    slot = get_slot_machine_spin(ROWS, COLS, symbol_count)   
    print_slot_machine(slot)
    winnings, winning_lines = check_winnings(slot, lines, bet, symbol_value)

    print(f"You won ${winnings}.")
    print("Winning lines:", *winning_lines)
    
    return winnings - total_bet


def main():
    """
    Main game loop:
    - Ask user to deposit money
    - Keep spinning until the user quits
    - Show final balance when quitting
    """
    balance = deposit()
    while True:
        print(f"Current balance is ${balance}")
        answer = input("Press enter to spin (q to quit): ")
        if answer == "q":
            break
        balance += spin(balance)
    
    print(f"You left with ${balance}")    


# Run the game
main()
