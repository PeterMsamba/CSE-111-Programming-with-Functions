def main():
    start = float(input("Whats the starting odometer in miles: "))
    end = starting = float(input("Whats the ending odometer in miles: "))
    gallons = starting = float(input("Whats the amount odometer in miles: "))
    
    #Fuel efficiciency
    effic = fomula_effic(start, end, gallons)
    final = convert_gallo_per_kilo(effic)
    print(effic)
    print(final)
def fomula_effic(start, end, gallons):
    mpg = float((end - start)/gallons)
    
    fomart_mpg = convert_gallo_per_kilo(mpg)
    return mpg
def convert_gallo_per_kilo(mpg):
    ip100k = 235.215/mpg
    return ip100k
main()