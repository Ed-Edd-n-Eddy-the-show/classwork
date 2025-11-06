# This program calculates sales commisions.
def main():
    # Create a variadle to control the loop.
    keep_going = 'y'
    # calculate aseries of commissions.
    while keep_going == 'y':
        #get a salesperson's sales and commission rate
        sales = input("enter the amount of sales: ")
        comm_rate = input("enter the commission rate")

        # calculate the commission
        