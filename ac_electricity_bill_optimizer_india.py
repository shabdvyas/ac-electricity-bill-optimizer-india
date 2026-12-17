"""AC electricity bill optimiser (India)."""
POWER={(1.0,3):950,(1.0,5):750,(1.5,3):1400,(1.5,5):1100,(2.0,3):1900,(2.0,5):1500} # watts
def monthly_units(tons,stars,hours,inverter=False):
    w=POWER.get((tons,stars),1200)
    duty=0.65 if inverter else 0.85  # compressor duty cycle
    return w/1000*hours*30*duty
def bill(units):
    slabs=[(100,4.0),(200,5.5),(300,7.0),(float("inf"),8.5)]; cost=0; prev=0
    for limit,rate in slabs:
        take=min(units,limit)-prev
        if take>0: cost+=take*rate
        prev=limit
        if units<=limit: break
    return cost
def main():
    for tons,stars,inv in [(1.5,3,False),(1.5,5,False),(1.5,5,True),(1.0,5,True)]:
        u=monthly_units(tons,stars,8,inv)
        print(f"{tons}T {stars}-star {'inverter' if inv else 'fixed   '} 8h/day: {u:.0f} units, ~Rs.{bill(u):.0f}/month")
    base=monthly_units(1.5,5,8,True)
    print(f"\nRaising set-point 24->26C saves ~12%: Rs.{bill(base)*0.12:.0f}/month")
    print("Clean filters monthly; seal door gaps; use fan with AC at 26C.")
if __name__=="__main__": main()
