print('Hi, I am Customer Palmer Robot.')
print('Welcome to Palmpay customer service Team. How may I help you?')

while True:
    print('\nMenu:')
    print('1. Dispute Transaction')
    print('2. Check Transaction Status')
    print('3. Report Lost/Stolen Card')
    print('4. Change PIN')
    print('5. Other Issues')
    
    user_input = input('Enter your choice (1-5): ').strip()
    
    if user_input == '1':
        print('\nDispute Transaction')
        print('A. Failed Airtime')
        print('B. Failed Transfer')
        print('C. Wrong Transaction')
        sub_choice = input('Enter your choice (A-C): ').strip().upper()
        if sub_choice in ['A', 'B', 'C']:
            transaction_id = input('Enter Transaction ID: ').strip()
            details = input('Please describe the issue: ').strip()
            print('Complaint logged successfully. Check back with us after 24 hours.')
        else:
            print('Invalid choice. Please try again.')
            
    elif user_input == '2':
        print('\nCheck Transaction Status')
        transaction_id = input('Enter Transaction ID: ').strip()
        print('Transaction Status: Successful')  # Replace with actual API call
        
    elif user_input == '3':
        print('\nReport Lost/Stolen Card')
        card_number = input('Enter Card Number: ').strip()
        print('Card reported lost/stolen. A replacement will be sent to you.')
        
    elif user_input == '4':
        print('\nChange PIN')
        old_pin = input('Enter Old PIN: ').strip()
        new_pin = input('Enter New PIN: ').strip()
        confirm_pin = input('Confirm New PIN: ').strip()
        if new_pin == confirm_pin:
            print('PIN changed successfully.')
        else:
            print('PINs do not match. Please try again.')
            
    elif user_input == '5':
        issue = input('Please describe your issue: ').strip()
        print('Complaint logged successfully. We will get back to you soon.')
        
    else:
        print('Invalid choice. Please try again.')