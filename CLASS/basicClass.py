class Basic:
    @staticmethod
    def add(a,b):
        return a+b
    
    @staticmethod
    def sub(a,b):
        return a-b

b1 = Basic()
print("addition:",b1.add(5,5))  
print("subtraction:",b1.sub(5,2))  