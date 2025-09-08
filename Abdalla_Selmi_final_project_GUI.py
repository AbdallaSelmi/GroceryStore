#import class from class file
from Abdalla_Selmi_final_project_CLASS import *
#import GUI Module
from tkinter import *
from functools import partial
import random, string #used in random receipt no function

class MyFrame(Frame):
    def __init__(self, root):
        '''Constructor method'''
        Frame.__init__(self, root) #Frame class initialization
        self.init_container() #initialize all widget containers
        self.cart = SmartCart() #initialize SmartCart dict object - key = Item object item selected, value = quantity
        self.welcome() #start the application
        self.data = StringVar(self, 'Subtotal: 0.0') #Associated with subtotal label

        
    def init_container(self):
        '''Initialize widget containers'''
        self.quantity_entries = [] #qunatity entry list
        self.states = [] #holds state if selected/not i-th list item holds selection for i-th item
 
    def clear_frame(self): 
        '''Clears the previous frame'''
        for widget in self.winfo_children():
            widget.destroy()

    def exit_application(self):
        '''Exits the program'''
        root.destroy()

 
    def welcome(self):
        '''1. Welcome window - refer spec file for details'''
        self.clear_frame()
        Label(self, text = '****Welcome to Instant Cart!****', background="gray70").pack(side = TOP)
        Button(self, text='Start Ordering', command=self.shop_by_category).pack(pady=10)#Start Ordering: Button – start the program, command = shop_by_category
        Button(self, text='Exit Application', command=self.exit_application).pack(pady=5)#Exit Application: Button – exit the program, command = exit_application
        #your code here
        

    def shop_by_category(self):
        '''2. Widget to display different category of items - refer spec file for details'''
        self.clear_frame()
        self.init_container()
        #your code here
        #a.	Choose Category: label 
        #b.	Dairy: Button – command = start (code below)
        #partial is a special method to pass an argument during button command
        #for dairy category Dairy.dairy_items will be passed to display all dairy item
        Label(self, text='Choose Category', font=('Helvetica', 14, 'bold')).pack(pady=10)
        Button(self, text="Dairy", command=partial(self.start, Dairy.dairy_items)).pack(pady=5)
        Button(self, text='Fruit & Vegetable', command=partial(self.start, FruitVegetable.veg_fruit_items)).pack(pady=5)
        Button(self, text='Poultry', command=partial(self.start, Poultry.poultry_items)).pack(pady=5)
        Button(self, text='Seafood', command=partial(self.start, Seafood.seafood_items)).pack(pady=5)
        Button(self, text='Go Back', command=self.welcome).pack(pady=10)
        #your code here
        #c.	Vegetable and Fruit - veg_fruit_button: Button – command = start (Same as dairy)
        #d.	Poultry and Meat - poultry_meat_button: Button – command = start(Same as dairy)
        #e.	Seafood: Button - seafood_button – command = start(Same as dairy)
        #f.	Go Back: Button – command = welcome (go back to #1)
        #layout manager for all the widgets
        
    def start(self, current_items):
        ''''3. Start ordering from selected category,
        list passed by command will be used as current_items'''
        self.clear_frame()
        self.init_container()

        Label(self, text='Name').grid(row=0, column=0)
        Label(self, text='Price').grid(row=0, column=1)
        Label(self, text='Qty').grid(row=0, column=2)
        Label(self, text='Exp Date').grid(row=0, column=3)
        Label(self, text='Specialty').grid(row=0, column=4)
        #creating widgets for items using a for loop
        #iterative over each item of current items and
        #create that many checkbutton, price, exp date and specialty label,and quantity entry
        row = 1######### or use enumerate
        
        for item in current_items:
            self.states.append(IntVar()) #keeps track if an item is selected
            Checkbutton(self, text=item.get_name(), variable=self.states[row - 1]).grid(row=row, column=0)
            Label(self, text=item.get_price()).grid(row=row, column=1)
            e = Entry(self, width=2)
            e.grid(row=row, column=2)
            self.quantity_entries.append(e)
            Label(self, text=item.get_expiration_date()).grid(row=row, column=3)
            Label(self, text=item.get_spec()).grid(row=row, column=4)
            row += 1
            #your code here
            #create and layout a price label, set text to item.get_price()
            #create and layout a quantity entry and append to quantity_entries, set width = 2
            #create and layout exp_date_label and set text to item.get_expiration_date() method
            #create and layout speciality_label and set text to item.get_spec() method

        Label(self, textvariable=self.data).grid(row=row, column=0, columnspan=2)
        Button(self, text='Select Categories', command=self.shop_by_category).grid(row=row+1, column=0)
        Button(self, text='Add to Cart', command=partial(self.add_to_cart, current_items)).grid(row=row+1, column=1)
        Button(self, text='Checkout', command=self.checkout).grid(row=row+1, column=2)

        #create and layout subtotal label, set textvaribale = self.data so it changes
        #with each add_to_cart button being pressedng
        #create and layout select categories: button, command = shop_by_category
        #create and layout add_to_cart_button, command = partial(self.add_to_cart, current_items)
        #create and layout button: checkout, command = self.checkout

    def add_to_cart(self, current_items): #####
        '''3. Added to cart, displays subtotal - see spec file for details layout'''
        for i in range(len(current_items)):
            if self.states[i].get() == 1:
                qty = self.quantity_entries[i].get()
                if qty.isdigit():
                    self.cart[current_items[i]] = self.cart.get(current_items[i], 0) + int(qty)
        self.data.set('Subtotal: {}'.format(self.cart.subtotal()))
        
            #your code here
            #get() the value of i-th item of self.states -> returns 1 if selected otherwise 0
            #if item is selected:
                #get the product quantity from quantity_entries using get() function
                #add item to self.cart dict where k = item object, v = quantity
                
        #your code here
        #set the StringVar to be the current subtotal (SmartCart object self.cart has subtotal method)
        #refer to class file
        
    def get_receipt_number(self):
        '''Generate random receipt number'''
        return  ''.join(random.choices(string.ascii_letters.upper() + string.digits, k=4))

    def checkout(self):
        '''4. Check out window '''
        self.clear_frame()
        
        Label(self, text='Your e-receipt:').grid(row=0, column=0, columnspan=5)
        Label(self, text='Receipt Number: ' + self.get_receipt_number()).grid(row=1, column=0, columnspan=5)

        Label(self, text='Name').grid(row=2, column=0)
        Label(self, text='Price').grid(row=2, column=1)
        Label(self, text='Qty').grid(row=2, column=2)
        Label(self, text='Exp Date').grid(row=2, column=3)
        Label(self, text='Specialty').grid(row=2, column=4)

        row = 3
        for item, qty in self.cart.items():
            Label(self, text=item.get_name()).grid(row=row, column=0)
            Label(self, text=item.get_price()).grid(row=row, column=1)
            Label(self, text=qty).grid(row=row, column=2)
            Label(self, text=item.get_expiration_date()).grid(row=row, column=3)
            Label(self, text=item.get_spec()).grid(row=row, column=4)
            row += 1

        Label(self, text='Subtotal: {}'.format(self.cart.subtotal())).grid(row=row, column=0, columnspan=2, pady=5)
        Label(self, text='Tax: {}'.format(self.cart.tax())).grid(row=row+1, column=0, columnspan=2)
        Label(self, text='Total: {}'.format(self.cart.total())).grid(row=row+2, column=0, columnspan=2)

        Label(self, text='Apply Coupon Code:').grid(row=row+3, column=0)
        self.coupon_entry = Entry(self)
        self.coupon_entry.grid(row=row+3, column=1)

        self.discount_label = StringVar(self, 'Discount: 0.0')
        self.total_label = StringVar(self, 'Discounted Total: 0.0')

        Button(self, text='Apply Discount', command=self.apply_discount).grid(row=row+3, column=2)
        Label(self, textvariable=self.discount_label).grid(row=row+4, column=0, columnspan=2)
        Label(self, textvariable=self.total_label).grid(row=row+5, column=0, columnspan=2)

        Label(self, text='Thank you for shopping with us!').grid(row=row+6, column=0, columnspan=5)
        Button(self, text='Exit', command=self.exit_application).grid(row=row+7, column=0, columnspan=5)
        # your code here to create and layout following widgets:
        # refer to receipt frame
        # Your e-receipt: Label
        # Receipt Number: Label - Randomly generated by program - text = get_receipt_number()
        # Name Price Quantity Expiration Date, Speciality: Header Label
        # Item purchased, price quantity, exp.date, specialty: Label - from cart dictionary
        # using for loop to iterate over self.cart.items()	
        # Subtotal: Label - get self.cart subtotal - new label 
        # Tax: Label - 4.3%
        # Total: Label - subtotal + tax
        # Apply coupon label
        # An entry to obtain the discount code, for e.g. SAVE10
        # Create discount calculate button and command is apply_discount
        # create two stringVar and initial text discount and discounted_total
        # ‘Thank you’ message: Label
        # Exit application: Button – exit the program- command = exit_application

    def apply_discount(self):
        code = self.coupon_entry.get()
        self.discount_label.set('Discount: {}'.format(self.cart.discount(code)))
        self.total_label.set('Discounted Total: {}'.format(self.cart.discounted_total(code)))

        # your code here
        # check if user entered any discount
        # set the two stringVar to cart's methods discount and discounted_total
        
        

#main driver code
#your code here
#create root window
root = Tk()
root.title("Instant Cart") #set window title
f = MyFrame(root)
f.pack()
root.mainloop()
#your code here
#create a myframe object and layout
#call mainloop

