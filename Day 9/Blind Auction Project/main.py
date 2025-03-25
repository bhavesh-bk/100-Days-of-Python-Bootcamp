# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary
import art
print(art.logo)
continue_auction = True
auction = {}
max = 0
k = ''
while continue_auction:
    name = input('Enter the name of the Bidder : ')
    bid = int(input('Enter the bid amount : '))
    auction[name] = bid
    choice = input('Are there any new Bids [Y/N]: ')
    if choice.lower() == 'n':
        continue_auction = False
    elif choice.lower() == 'y' :
        print('\n' * 100)
    for key in auction:
        if auction[key] > max :
            max = auction[key]
            k = key
print(f'{k} had the highest bid of {max}\n')
