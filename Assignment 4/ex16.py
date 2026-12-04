# Bonus: Marks Converter (Closure)

def make_percent(total):

    def percentage(obtained):
        return obtained / total * 100

    return percentage


out_of_50 = make_percent(50)
out_of_75 = make_percent(75)

print(out_of_50(40))
print(out_of_75(60))