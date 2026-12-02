def execute_batch(stock, operation):
    test = stock.copy()
    for source, target, quantity in operation:
        if quantity > 0 and source != target:
            source_quantity = test.get(source, 0)

            if source_quantity >= quantity:
                test[source] = source_quantity - quantity
                test[target] = test.get(target, 0) + quantity
                continue

        return False
    stock.clear()
    stock.update(test)
    return True
stock = {'A':5,'B':0}
assert execute_batch(stock, [("A", "B", 3)]) is True and stock == {"A": 2, "B": 3}
stock.clear()
stock.update({'A':5})
assert execute_batch(stock, [("A", "B", 3), ("A", "C", 3)]) is False and stock == {"A": 5}