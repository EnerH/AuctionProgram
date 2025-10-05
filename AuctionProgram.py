# Blind Auction Program

# Dictionary to store bids
bids = {}

def find_highest_bidder(bid_record):
    highest_bid = 0
    winner = ""
    for bidder in bid_record:
        bid_amount = bid_record[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    return winner, highest_bid

# Auction loop
print("Welcome to the Blind Auction!")
while True:
    name = input("Enter your name: ")
    bid = float(input("Enter your bid amount ($): "))
    bids[name] = bid
    
    more_bidders = input("Are there any other bidders? Type 'yes' or 'no': ").lower()
    if more_bidders == 'no':
        break
    print("\n" + "-" * 40 + "\n")  # Clear the screen visually for next bidder

# Find and announce the winner
winner, highest_bid = find_highest_bidder(bids)
print("\n" + "=" * 40)
print("Auction Results")
print("=" * 40)
print(f"The winner is {winner} with a bid of ${highest_bid:.2f}!")
print("=" * 40)