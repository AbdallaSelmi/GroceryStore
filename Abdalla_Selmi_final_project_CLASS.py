#-------------------------------------------------------------------------------
# Final Project
# Student Name: Abdalla Selmi
# Submission Date: 5/4/2025
#-------------------------------------------------------------------------------
# Honor Code Statement: I received no assistance on this assignment that
# violates the ethical guidelines as set forth by the
# instructor and the class syllabus.
#-------------------------------------------------------------------------------
# References: 
#-------------------------------------------------------------------------------
# Notes to grader: 
#-------------------------------------------------------------------------------
# Your source code below
#-------------------------------------------------------------------------------

class SmartCart(dict):
    '''dict subclass to maintain user cart'''
    discount_coupon = {'SAVE10': 10, 'SAVE20': 20, 'SAVE30': 30}
    def subtotal(self):
        '''Returns subtotal from a dictionary object'''
        total = 0
        for item, qty in self.items(): #iterate over each key, value in dict
            total += item.get_price() * qty #obtain the price and quantity for each key
        return total #add to total variable after multiplying price with the quantity
    
    def tax(self):
         return round(self.subtotal() * 0.043, 2) #your code here
    
    def total(self): # before discount
        return round(self.subtotal() + self.tax(), 2) #your code here

    def discount(self, coupon_code): #calculate discount
        code = coupon_code.strip().upper()
        if code in SmartCart.discount_coupon:
            return round(self.total() * SmartCart.discount_coupon[code] / 100, 2)
        return 0.0 # your code here

    def discounted_total(self, coupon_code): #after discount if applied
        return round(self.total() - self.discount(coupon_code), 2) # your code here
        

class Item(object):
    '''Item class defines an item
    available in store. Item object saved in
    lists per category'''
    
    def __init__(self, category, name, price, expiration_date):
        '''Initialization method'''
        self.__category = category
        self.__name = name
        self.__price = float(price)
        self.__expiration_date = expiration_date
        #your code here
        #assuming all the variables are private. 
        
    #define all the get methods to obtain the instance variables. 
    #define a __str__ method to obtain all four instance attributes.        
    def get_category(self):
        return self.__category

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_expiration_date(self):
        return self.__expiration_date

    def __str__(self):
        return 'Category: {} | Name: {} | Expiration: {}'.format(
            self.__category, self.__name, self.__expiration_date)

class Dairy(Item):
    dairy_items = []
    def __init__(self, category, name, price, expiration_date, tag):
        super().__init__(category, name, price, expiration_date)
        self.__pasture_raised = 'Pasture Raised' if tag == 'PR' else 'Non pasture Raised'
        Dairy.dairy_items.append(self)

    def get_spec(self):
        return self.__pasture_raised #your code here
        #return __pasture_raised 

#define FruitVegetable, Seafood and Poultry Subclass
#these are alll polymorphic class.
class FruitVegetable(Item):
    veg_fruit_items = []

    def __init__(self, category, name, price, expiration_date, tag):
        super().__init__(category, name, price, expiration_date)
        if tag == 'OR':
            self.__organic = 'Organic'
        else:
            self.__organic = 'Non Organic'
        FruitVegetable.veg_fruit_items.append(self)

    def get_spec(self):
        return self.__organic

class Seafood(Item):
    seafood_items = []

    def __init__(self, category, name, price, expiration_date, tag):
        super().__init__(category, name, price, expiration_date)
        if tag == 'WC':
            self.__wild_caught = 'Wild Caught'
        else:
            self.__wild_caught = 'Farm Raised'
        Seafood.seafood_items.append(self)

    def get_spec(self):
        return self.__wild_caught

class Poultry(Item):
    poultry_items = []

    def __init__(self, category, name, price, expiration_date, tag):
        super().__init__(category, name, price, expiration_date)
        if tag == 'OR':
            self.__organic = 'Organic'
        else:
            self.__organic = 'Non Organic'
        Poultry.poultry_items.append(self)

    def get_spec(self):
        return self.__organic

#process file
#open file, read information, create different category of objects
with open('grocery_list.txt') as f:
    for line in f:
        parts = line.strip().split('|')
        if len(parts) == 5:
            name, tag, category, price, exp_date = parts
        else:
            name, category, price, exp_date = parts
            tag = ''

        if category == 'Dairy':
            Dairy(category, name, price, exp_date, tag)
        elif category in ['FruitVegetable', 'Fruit', 'Vegetable']:
            FruitVegetable(category, name, price, exp_date, tag)
        elif category == 'Seafood':
            Seafood(category, name, price, exp_date, tag)
        elif category == 'Poultry':
            Poultry(category, name, price, exp_date, tag)

'''
Testing code to check object creation per category list
Comment out when done. After successful completion
of class, the following code will print each item in the input file
'''



#print('+++++ Dairy +++++')
#for item in Dairy.dairy_items:
    #print(item)

#print('+++++ Fruit & Vegetable ++++')
#for item in FruitVegetable.veg_fruit_items:
    #print(item)

#print('+++++ Seafood +++++')
#for item in Seafood.seafood_items:
    #print(item)

#print('+++++ Poultry +++++')
#for item in Poultry.poultry_items:
    #print(item)

Item.dairy_items = Dairy.dairy_items






          

