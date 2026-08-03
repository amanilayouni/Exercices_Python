
def test_distinct(liste):
    
    if len(liste) == len(set(liste)):
        
        return True
    else:
        return False

print(test_distinct([1, 5, 7, 9]))

print(test_distinct([2, 4, 5, 5, 7, 9]))