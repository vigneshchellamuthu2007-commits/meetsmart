
print("===== ELECTRICITY BILL CALCULATOR =====")

units = int(input("enter the consumed unit: "))

if units <= 200:
    bill = units * 1.50
else:
    bill = (200 * 1.50) + ((units - 200) * 10)

print("basic bill: Rs.", bill)

if bill > 1500:
    extra = bill * 10 / 100
    bill = bill + extra
    print("extra charge (10%): Rs.", extra)

print("--------------------------------")
print("total electricity bill: Rs.", bill)
print("thank you")

