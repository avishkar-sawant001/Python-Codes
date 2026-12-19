class DataFilter:
    def filter_numbers(self,data):
        int_float_list = []
        
        for i in data:
                
                if isinstance(i,(int,float)):
                    int_float_list.append(i)
                     
        return int_float_list

data1 = input("Enter the list :").split()
obj1 = DataFilter()
print(obj1.filter_numbers(data1))
        
data = ["Avishkar",45,34.5,00.23,'A','B',"Hello World"]

obj = DataFilter()
print(obj.filter_numbers(data))
