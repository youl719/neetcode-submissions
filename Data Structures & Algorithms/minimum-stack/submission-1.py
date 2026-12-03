class MinStack:

    def __init__(self):
        self.stack = []
        self.min_prefix = []
    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_prefix or val<= self.min_prefix[-1]:
            self.min_prefix.append(val)
        else: 
            self.min_prefix.append(self.min_prefix[-1]) 
        return None

    def pop(self) -> None:
        del self.stack[-1]
        del self.min_prefix[-1]
        return None

    def top(self) -> int:
       return self.stack[-1] 

    def getMin(self) -> int:
        return self.min_prefix[-1]
        
