# Main class
class Ticket:
    price = 250

    def __init__(self, ticket_type, concert, seat):
        self.ticket_type = ticket_type
        self.concert = concert
        self.seat = seat
        self.confirmed = False

    def confirm(self):
        self.confirmed = True

    def cancel(self):
        self.confirmed = False

    def show_details(self):
        print("\nTicket type:", self.ticket_type)
        print("Concert:", self.concert)
        print("Seat:", self.seat)
        print("Price:", self.price)
        print("Status:", 'active' if self.confirmed else 'inactive')

    def __repr__(self):
        return f"{self.ticket_type} | {self.concert} | Seat: {self.seat} | Price: {self.price} | Status: {self.confirmed}"

# Sub-classes
class N_Ticket(Ticket):
    def __init__(self, ticket_type, concert, seat):
        super().__init__(ticket_type, concert, seat)


class S_Ticket(Ticket):
    def __init__(self, ticket_type, concert, seat):
        super().__init__(ticket_type, concert, seat)
        self.price = Ticket.price * 0.9

class V_Ticket(Ticket):
    def __init__(self, ticket_type, concert, seat):
        super().__init__(ticket_type, concert, seat)
        self.price = Ticket.price * 1.5


# System class
class System_Ticket:
    def __init__(self):
        self.tickets = []

    def create_ticket(self, ticket_type, concert, seat):
        if ticket_type == "Normal":
            return N_Ticket(ticket_type, concert, seat)
        elif ticket_type == "Staff":
            return S_Ticket(ticket_type, concert, seat)
        elif ticket_type == "VIP":
            return V_Ticket(ticket_type, concert, seat)
        raise ValueError("Invalid ticket type")
    
    def add_ticket(self,t):
        return self.tickets.append(t)
    
    def ticket_status(self, t):
        print("Do you wanna confirm this ticket?\n**Press 'Y' for yes, 'N' for no**: ")
        while True:
            x = input(f'Press:"Y" or "N"').lower()
            if x == 'y':
                t.confirm()
                break
            elif x == 'n':
                t.cancel()
                break
            else:
                print(f'Try again, only "Y" or "N" is allowed')

    def view_all_tickets(self):
        if not self.tickets:
            print("No ticket created")
            return
        i = 1
        for t in self.tickets:
            print(f"\n[{i}]")
            t.show_details()
            i += 1

    def view_last_ticket(self):
        if not self.tickets:
            print("No ticket created")
            return
        print(self.tickets[-1].__repr__())

    def delete_ticket(self):   
        if not self.tickets:
            print("No ticket created")
            return
        print("Enter which numbered ticket you wanna delete: ")
        try:
            ind = int(input("Enter the number: "))
            self.tickets.pop(ind-1)
            print(f"Sucessfully removed number {ind} ticket")
        except ValueError as ve:
            print("Only type positive integer number assigned to the ticket\n", ve)
        except Exception as e:
            print("Only type positive integer number assigned to the ticket\n", e)
    
    def change_status(self):
        if not self.tickets:
            print("No ticket created")
            return
        while True:
            self.view_all_tickets()
            try:
                ind = int(input("Enter which numbered ticket you wanna change status: "))
                if ind < 1 or ind > len(self.tickets):
                    print("Number can only be positive integer more than Zero")
                    continue
                if self.tickets[ind-1].confirmed:
                    self.tickets[ind-1].cancel()
                else:
                    self.tickets[ind-1].confirm()
                print(f"Sucessfully changed status of {ind} ticket")
                break
            except ValueError as ve:
                print("Only type positive integer number assigned to the ticket\n", ve)
            except Exception as e:
                print("Only type positive integer number assigned to the ticket\n", e)

    def uprecord_ticket(self):
        if not self.tickets:
            print("No ticket created")
            return
        while True:
            print("Which numbered ticket, you want to uprecord?")
            self.view_all_tickets()
            try:    
                user_choice = int(input("Enter your choice: ")) - 1
                if user_choice < 0 or len(self.tickets) <= user_choice:
                    print("Number can only be positive integer more than 'zero' and assigned to the ticket ")
                    continue

                print("\nWhich ticket you want to replace it with?\n")
                
                print(f"1-- Normal ticket")
                print(f"2-- Staff ticket")
                print(f"3-- VIP ticket")

                replace_with = int(input())

                if replace_with == 1:
                        self.tickets[user_choice] = self.create_ticket("Normal", input("Concert name: "), input("Seat number: "))
                        print("Uprecordd with normal ticket")
                        self.ticket_status(self.tickets[user_choice])
                        break

                elif replace_with == 2:
                        self.tickets[user_choice] = self.create_ticket("Staff", input("Concert name: "), input("Seat number: "))
                        print("Uprecordd with staff ticket")
                        self.ticket_status(self.tickets[user_choice])
                        break

                elif replace_with == 3:
                        self.tickets[user_choice] = self.create_ticket("VIP", input("Concert name: "), input("Seat number: "))
                        print("Uprecordd with VIP ticket")
                        self.ticket_status(self.tickets[user_choice])
                        break
                else:
                    print("Only choose numbers from '1' to '3'")
                    continue
            except ValueError as ve:
                print("Only type positive integer number assigned to the ticket\n", ve)
            except Exception as e:
                print("Only type positive integer number assigned to the ticket\n", e)


# Main Function
def main():
    s = System_Ticket()

    while True:
        print(f"0-- Enter 0 to EXIT")
        print(f"1-- Enter 1 to buy normal ticket")
        print(f"2-- Enter 2 to buy staff ticket")
        print(f"3-- Enter 3 to buy VIP ticket")
        print(f"4-- Enter 4 to view all tickets")
        print(f"5-- Enter 5 to view last ticket")    
        print(f"6-- Enter 6 to delete any ticket")
        print(f"7-- Enter 7 to change status of any ticket")
        print(f"8-- Enter 8 to uprecord any ticket")

        try:
            x = int(input("\nEnter your choice: ")) 

            if x == 1:
                t = s.create_ticket("Normal", input("Concert name: "), input("Seat number: "))
                s.add_ticket(t)
                print("Normal ticket created")
                s.ticket_status(t)

            elif x == 2:
                print(f"You're eligible for 10% discount")
                t = s.create_ticket("Staff", input("Concert name: "), input("Seat number: "))
                s.add_ticket(t)
                print("Staff ticket created")
                s.ticket_status(t)

            elif x == 3:
                print(f"You will be charged 1.5 times the original value")
                t = s.create_ticket("VIP", input("Concert name: "), input("Seat number: "))
                s.add_ticket(t)
                print("VIP ticket created")
                s.ticket_status(t)

            elif x == 4:
                s.view_all_tickets()

            elif x == 5:
                s.view_last_ticket()

            elif x == 6:
                s.delete_ticket()     

            elif x == 7:
                s.change_status()

            elif x == 8:
                s.uprecord_ticket()

            elif x == 0:
                print("Safely exited")
                break

            elif x < 0 or x > 8:
                print("Integer out of range")
                continue
        
        except ValueError as ve:
                print("Only type positive integer number assigned to the ticket\n", ve)
        except Exception as e:
            print("Only type positive integer number assigned to the ticket\n", e)
        
main()