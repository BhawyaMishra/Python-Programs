print('''  ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\
                         `'-------'`
                       .-------------.
                   jgs/_______________\ \n''')

def find_highest_bidder(bidding_dict):
    winner=""
    highest_bid=0
    for bidder in bidding_dict:
        bid_amt=bidding_dict[bidder]
        if bid_amt>highest_bid:
            highest_bid=bid_amt
            winner=bidder

    print(f"\nThe winner is {winner} with a bid of ${highest_bid}")

bids={}
continue_bidding=True
while continue_bidding:
    name=input("What is your name?: ")
    price=int(input("What is your bid?: $"))
    bids[name]=price
    should_continue=input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()
    if should_continue=="no":
        continue_bidding=False
        find_highest_bidder(bids)
    elif should_continue=="yes": 
        print("\n"*20) 