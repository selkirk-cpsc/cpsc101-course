# -------------------------------
# GOOD VERSION (cooperative super)
# -------------------------------

call_order = [] # Keeping track of action() call order

class Base:
    counter = 0

    def action(self):
        call_order.append(__class__.__name__) # adding class name to call order
        Base.counter += 1
        print(f"Base.action (counter={Base.counter})")
        


class Left(Base):
    def action(self):
        call_order.append(__class__.__name__) # adding class name to call order
        print("Left.action")
        # BAD: direct call into Base ignores cooperation
        # Base.action(self)
        # GOOD: Follow the MRO
        super().action()   # next in MRO


class Right(Base):
    def action(self):
        call_order.append(__class__.__name__) # adding class name to call order
        print("Right.action")
        # BAD: direct call into Base ignores cooperation
        # Base.action(self)
        # GOOD: Follow the MRO
        super().action()   # next in MRO


class Child(Left, Right):
    def action(self):
        call_order.append(__class__.__name__) # adding class name to call order
        print("Child.action")
        # BAD: calling both parents causes duplicate base work
        # LeftBad.action(self)
        # RightBad.action(self)
        # GOOD: Follow the MRO
        super().action()   # next in MRO

if __name__ == "__main__":
    print("\n=== DEMO (Good) ===")
    Base.counter = 0
    call_order.clear()

    print("\nCalling action()")
    print('-'*10)
    c = Child()
    c.action()

    print("\nFinal Base.counter")
    print('-'*10)
    print("counter =", Base.counter)
    
    print("\nComparing MRO and call order")
    print('-'*10)
    print("MRO:                 ", [cls.__name__ for cls in Child.mro()])
    print("Actual call order:   ", call_order)
