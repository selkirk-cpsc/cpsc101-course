# -------------------------
# BAD VERSION (manual calls)
# -------------------------

call_order = [] # Keeping track of action() call order

class Base:
    counter = 0

    def action(self):
        call_order.append(__class__.__name__) # adding class name to call order
        Base.counter += 1
        print(f"Base.action (counter={Base.counter})")


class LeftBad(Base):
    def action(self):
        call_order.append(__class__.__name__) # adding class name to call order
        print("LeftBad.action")
        # BAD: direct call into Base ignores cooperation
        Base.action(self)
        

class RightBad(Base):
    def action(self):
        call_order.append(__class__.__name__) # adding class name to call order
        print("RightBad.action")
        # BAD: direct call into Base ignores cooperation
        Base.action(self)

class ChildBad(LeftBad, RightBad):
    
    def action(self):
        print("ChildBad.action")
        call_order.append(__class__.__name__) # adding class name to call order
        # BAD: calling both parents causes duplicate base work
        LeftBad.action(self)
        RightBad.action(self)


if __name__ == "__main__":
    print("\n=== DEMO (Bad) ===")
    Base.counter = 0
    call_order.clear()

    print("\nCalling action()")
    print('-'*10)
    c = ChildBad()
    c.action()

    print("\nFinal Base.counter")
    print('-'*10)
    print("counter =", Base.counter)
    
    print("\nComparing MRO and call order")
    print('-'*10)
    print("MRO:                 ", [cls.__name__ for cls in ChildBad.mro()])
    print("Actual call order:   ", call_order)