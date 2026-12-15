class DataTracker:
    def __init__(self,data_used):
        self.data_limit = 2000
        self.data_used = data_used

    def calculate_remaining(self):
        return self.data_limit - self.data_used

    def display(self):
        print("\n-----DATA USAGE REPORT-----")
        print("Daily Data Limit :",self.data_limit,"MB")
        print("Data Used :",self.data_used,"MB")
        print("Remaining Data :",self.calculate_remaining(),"MB")

while True:
    try:
        data_used = int(input("Enter Data Used(MB) :"))
        if 0 <= data_used <= 2000:
            break
        else:
            print("Invalid Input!!!")
            print("Please Try Again!!!!")
    except ValueError:
        print("Invalid Input!!!")
        print("Please Try Again!!!!")
obj = DataTracker(data_used)
obj.display()
