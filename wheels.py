"""
requirments 

1---customers can rent wheels for specific amount of time (atleast one hour)

2---one customer can rent more than wheel 

3---customer can choace between three kind of wheels (single wheel veh, double wheel veh,three wheel veh )

4---customers can increase the rent time but not decrease it 

5---shop contains x,y,z wheels of each type

6---customers can ask for the price for each wheel type

7---customer can register 

8---customer can login if he have accound  and can logout  

9---the customer could pay with more than one way 

"""


"""
identifying the classes 

1---customer 

2---wheels 



3---renting 

4---shop

        inventory

5---payments 
"""

"""
relationships 

1---customer renting a wheels (relationship as object  "association class in the uml ") "association"    

2---three different kinds of wheels is a specials of the wheel "is a "

3---shop contain wheels (composition) 



5---the shop has rents 

6---customer make payment  (customer has rents and rents has payments )

7---rent has payment 

8---shop has payments (shop has rents and rents has payment)

9--shop has a inventory and this is a composition relationship 
"""
from datetime import datetime , timedelta


# class registeration:


#     def __init__(self):
        

#         self.customers=[]

    







class customer:

    def __init__(self,name,id):

        self.name=name 

        self.id=id 

        self.rentings=[]

        # self.payment_method=None 

    

    def all_my_rents(self):


        i=1 

        for rent in self.rentings:

            print(f"the {i} rent was at {rent.date} and for a wheel of type {rent.wheel_type} and the duration was {rent.duration}")

            i+=1
        

        if i==1:

            print("you don't have any rents yet")

    def my_current_rent_end(self):

        if len(self.rentings)==0 or self.rentings[-1].ended:

            return None 
        

        else:

            return self.rentings[-1].when_is_the_end()
    

    def my_current_rents(self):
        x=1
        for i in range(-1,-1*len(self.rentings)-1,-1):

            if self.rentings[i].ended==False:

                print(f"the {x} rent :was at {self.rentings[i].date} and the duration was {self.rentings[i].duration} ")
                x+=1



            else:

                break


        if x==1:

            print("you don't have any current rents ") 
                

    
    def pay_for_rent(self):


        ...



class wheel:

    def __init__(self,type,price_for_hour):

    
        self.type=type 

        self.price_for_hour=price_for_hour


        self.rented_or_not=False

    

    def price(self):

        return self.price_for_hour




class one_wheel(wheel):

    def __init__(self):

        super().__init__("1 wheel",10)


class two_wheels(wheel):

    def __init__(self):

        super().__init__("2 wheels",20)


class three_wheels(wheel):

    def __init__(self):

        super().__init__("3 wheels",30)




class renting:

    def __init__(self,customer,wheel_type,duration):

        self.customer=customer
        self.wheel_type=wheel_type

        self._duration=duration

        self.ended=False

        self.start=datetime.now().strftime('%H:%M:%S')

        self.end=(timedelta(hours=self.duration)+datetime.now())

        self._date=datetime.now().strftime("%d/%m/%Y, %H:%M:%S") 

        self.price_()

        self.payment_method=None 



    @property
    def duration(self):

        return self._duration
    

    @duration.setter
    def duration(self,value):

        if value>0:

            self._duration=value
        

        else:

            return print("not valid value for the duration ")
    



    @property
    def date(self):

        return self._date
    

    @date.setter
    def date(self,value):

        self._date=value
        


    

    def when_is_the_end(self):


        if self.ended==False:

             tot_seconds=(self.end-datetime.now()).total_seconds()



             return f"{tot_seconds//3600} H {(tot_seconds%3600)//60} M {tot_seconds%60} S"
    

        else:
            
            return ""



    def price_(self):

        if self.wheel_type==1:

            self.price=self.duration*one_wheel().price()
        

        elif self.wheel_type==2:

            self.price=self.duration*two_wheels().price()
        
        else:

            self.price=self.duration*three_wheels().price()
    

    

    @property
    def payment(self):

        return self.payment_method
    

    @payment.setter
    def payment(self,method):

        self.payment_method=method


class inventory:

    def __init__(self,n_type1,n_type2,n_type3):

        self.number_of_type1=n_type1
        self.number_of_type2=n_type2
        self.number_of_type3=n_type3

    

    def available_wheels(self,type):

        if type=="1":

            return self.n_type1
        
        elif type=="2":

            return self.n_type2


        elif type=="3":

            return self.n_type3

        else:

            return 0 
    

    def renting(self,type):


        if type=="1":

             self.number_of_type1-=1
        
        elif type=="2":

             self.number_of_type2-=1


        elif type=="3":

             self.number_of_type3-=1







class shop:


    def __init__(self,name,type1_wheels_number,type2_wheels_number,type3_wheel_number):

        self.name=name

        self.inventory=inventory(type1_wheels_number,type2_wheels_number,type3_wheel_number)

        self.open=True


        self.customers=[]

        self.rents=[]

        # self.type1=[]
        # self.type2=[]
        # self.type3=[]


        # for i in range(1,max(self.n_type1,self.n_type2,self.n_type3)+1):

        #     if i <self.n_type1:

        #         self.type1.append(one_wheel())
            
        #     if i <self.n_type2:

        #         self.type2.append(two_wheels())

        #     if i <self.n_type3:

        #         self.type3.append(three_wheels())
    




    

    def price_for_wheel(self,type):

        if type==1:

            return one_wheel().price()
        
        elif type==2:

            return two_wheels().price()
        
        elif type==3:

            return three_wheels().price()
        else:
            return None         



    def rent_wheel(self,rent_obj):



        if self.inventory.available_wheels(rent_obj.wheel_type)>0:

            
            self.inventory.renting(rent_obj.wheel_type)



            


            self.rents.append(rent_obj)
            customer.rentings.append(rent_obj)

            self.customers.append(customer)

            return True 
        

        else:
            return False 
    


    def all_customers_made_rents(self):
        i=1
        for cus in self.customers:

            print(f"{i}: {cus.name} and his id is {cus.id}")
            i+=1
    


    def all_rents(self):
        i=1
        for rent in self.rents:

           print(f"{i} rend is from {rent.customer.name} and the type of the wheel is {rent.wheel_type} and the duration is {rent.duration}") 

           i+=1




    def rents_of_specific_customer(self,customer):#customer specific 

        

        customer.all_my_rents()

    

    def most_used_payment_method(self):
        paypal_n=0
        credit_card_n=0
        for customer in self.customers:

            for rent in customer.rentings:

                if rent.payment.type=="paypal":
                    paypal_n+=1
                

                elif rent.payment.type=="credit_card":

                    credit_card_n+=1
        

        if paypal_n>credit_card_n:

            return "paypal"
        
        elif credit_card_n>paypal_n:
            return "credit card"
        
        elif credit_card_n==paypal_n:

            return "both"



         
class payments:
    options=['paypal','creditcards']

    def __init__(self,amount,type):

        

        self.amount=amount
        self.type=type



    def process_the_pay(self):

        ...


class paypal(payments):

    def __init__(self,amount):

        super().__init__(amount,"paypal")
    

    def process_the_pay(self):
        ...


class credit_card(payments):


    def __init__(self, amount):
        super().__init__(amount,"credit_card")
    

    def process_the_pay(self):
        ...

    





class controller:


    def __init__(self):

        
        self.shop_object=shop("rr",10,10,10)

        self.current_customer=None 

    

    def is_there_customer(self):

        return self.current_customer is not None 


    def run(self):


        print("""

                1--create account 
              
                2--rent a wheel 

                3--ask for a wheel price 
              
                4--my current rents 
              
                5--my all rents 
              
                6--end of the current rent 
              
                7--show the payment ways 
              
                8--logout 
              
                9--exit


            """)
        

        while True:

            inp=input("\nenter your choice: ")

            if inp=="1":


                    name=input("enter your name: ")
                    id=input("enter your id: ")

                    self.current_customer=customer(name,id)
        


            elif inp=="2":

                if self.is_there_customer():



                    wheel_type=input("""

                                    enter the wheel type 
                                    
                                    1---one wheel

                                    2---two wheels 

                                    3---three wheels 

                                """)
                    
                    duration=int(input("enter the duration of the renting: "))


                    rent_obj=renting(self.current_customer,wheel_type,duration)



                    if self.shop_object.available_wheels(wheel_type):
                        print(f"the price for this rent will be {rent_obj.price}  ")    


                        pay_way=input("""

                                choase one of those payment options

                                1---paypall

                                2---credit card

                                3---z 

                         """)
                        

                        if pay_way=="1":

                            rent_obj.payment=paypal(rent_obj.price)
                        

                        elif pay_way=="2":

                            rent_obj.payment=credit_card(rent_obj.price)
                        
                        else:

                            print("this is not valid option ")

                            continue


                        #ask for the nessecay infos for the pay

                        #process_payment 

                         
                        rent_obj.payment.process_the_pay()


                        print(f"the renting time starts from now: {datetime.now().strftime("%H:%M:%S")}")


                    else:


                        print("this type of wheel is not avaiable now ")


                else:

                    print("register first")
            

            elif inp=="3":


                    
                    wheel_type=int(input("""

                                        enter the wheel type 
                                    
                                    1---one wheel

                                    2---two wheels 

                                    3---three wheels 

                                """))
                    
                    if self.shop_object.price_for_wheel(wheel_type) is not None:

                        print(f"the price for the {wheel_type} is {self.shop_object.price_for_wheel(wheel_type)} for a hour ")


                    else:

                        print("not valid type")
            

            elif inp=="4":

                if self.is_there_customer():

                    self.current_customer.my_current_rents()
                

                else:

                    print("login first ")
            

            elif inp=="5":

                if self.is_there_customer():

                    self.current_customer.all_my_rents()
                

                else:

                    print("login first ")
            

            elif inp=="6":



                if self.is_there_customer():

                    
                    if self.current_customer.my_current_rent_end() is None:

                        print("you don't have any current rents ")
                    

                    else:


                        print(f"your current rents will ends at {self.current_customer.my_current_rent_end()}")


                else:

                    print("login first")   

            

            elif inp=="7":


                for x in payments.options:

                    print(x)



            elif inp=="8":

                self.current_customer=None 

                print("done ")


            elif inp=="9":

                print("byi")

                break


            else:

                print("not valid option")




if __name__=="__main__":

    main_obj=controller()

    main_obj.run()




