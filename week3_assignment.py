print("=== Streaming Movie Rental System ===")
print("Enter rental period: 24hour, 48hour, or weekly. Type 'done' when finished selecting movies ")
total_cost = 0 
while True :
    rental_period_type = input( 'Enter rental period: ')
    if rental_period_type == 'done' :
        break 
    elif rental_period_type == '24hour' :
        price = 3.99 
        print( f'Enter rental period:  {price}') 
    elif rental_period_type == '48hour' :
        price = 5.99 
        print(f' Enter rental period:  {price}')
    elif rental_period_type == 'weekly' :
        price = 8.99
        print(f' Enter rental period: {price}')
    else: 
         print('Please, enter the valid category')
         continue
    total_cost += price
    print(f'Current total: {total_cost}' )
 
binge_watcher_discount = '-3.50'
if total_cost >= 25 :
    binge_watcher_discount = 3.50 # 53.940000000000005 - '3.50'
    final_cost = total_cost - binge_watcher_discount
else : 
    final_cost = total_cost 

print(f'=== Rental Summary ===')
print(f'Subtotal: ${final_cost}')
print(f'Binge Watcher Discount: ${binge_watcher_discount}')
print(f'Final Total: ${final_cost}')
print(f'Thank you for your rental! ')